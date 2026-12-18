
from app.services.github_service import GitHubService
from app.services.source_service import SourceService
from app.services.code_parser import PythonCodeParser
from app.services.graph_service import CodeKnowledgeGraph
from app.services.code_retrieval import CodeRetrieval
from app.services.llm_service import LLMService


class RepositoryAnalyzer:

    def __init__(self):

        self.github_service = GitHubService()
        self.source_service = SourceService()
        self.code_parser = PythonCodeParser()
        self.graph_builder = CodeKnowledgeGraph()
        self.code_retrieval = CodeRetrieval()
        self.llm_service = LLMService()

    async def analyze_repository(self, repository_url: str):

        # Step 1: Retrieve repository information
        repository = await self.github_service.get_repository_info(
            repository_url
        )

        owner = repository["owner"]
        name = repository["name"]
        branch = repository["default_branch"]

        # Step 2: Retrieve repository file tree
        files = await self.github_service.get_repository_tree(
            owner,
            name,
            branch
        )

        # Step 3: Download Python source files
        source_files = await self.source_service.download_python_files(
            owner,
            name,
            branch,
            files
        )

        self.source_files = source_files

        # Step 4: Parse each Python file
        analyzed_files = []

        for source_file in source_files:

            analysis = self.code_parser.parse_file(
                source_file["path"],
                source_file["content"]
            )

            analyzed_files.append(analysis)

        # Step 5: Build knowledge graph
        graph = self.graph_builder.build_graph(analyzed_files)

        graph_statistics = self.graph_builder.get_graph_statistics()

        # Step 6: Return combined analysis
        return {
            "repository": repository,
            "total_repository_files": len(files),
            "total_python_files": len(source_files),
            "analyzed_files": analyzed_files,
            "graph_statistics": graph_statistics
        }
    def retrieve_component(self, source_code: str, component_name: str):

        return self.code_retrieval.extract_component(
            source_code,
            component_name
        )
    
    def retrieve_from_graph(self, component_name: str, source_files: list):

        matches = []

        for node_id, data in self.graph_builder.graph.nodes(data=True):

            if (
                data.get("type") in ["function", "method", "class"]
                and data.get("name") == component_name
            ):
                matches.append({
                    "node_id": node_id,
                    "type": data.get("type"),
                    "file": data.get("file")
                })

        results = []

        for match in matches:

            source_file = next(
                (
                    file for file in source_files
                    if file["path"] == match["file"]
                ),
                None
            )

            if source_file is None:
                continue

            retrieved = self.retrieve_component(
                source_file["content"],
                component_name
            )

            if retrieved:
                results.append({
                    **match,
                    **retrieved
                })

        return results
    
    def ask_question(self, question: str, source_files: list):

        context = []

        relevant_files = self.retrieve_relevant_context(
            question,
            source_files
        )

        for file_data in relevant_files:

            context.append(
                f"FILE: {file_data['path']}\n"
                f"SOURCE CODE:\n{file_data['content']}"
            )

        repository_context = "\n\n".join(context)

        prompt = f"""
You are CodeGenome, a Python codebase analysis assistant.

Answer the user's question using only the supplied repository context.

If the answer cannot be found in the supplied code, say so.
Do not invent functions, classes, or relationships.

REPOSITORY CONTEXT:
{repository_context}

USER QUESTION:
{question}
"""

        return self.llm_service.generate_response(prompt)
    
    def retrieve_relevant_context(self, question: str, source_files: list):

        question_words = set(question.lower().replace("?", "").split())

        relevant_files = []

        for file_data in source_files:

            file_path = file_data["path"]

            for node_id, data in self.graph_builder.graph.nodes(data=True):

                if data.get("file") != file_path:
                    continue

                component_name = data.get("name", "")

                if (
                    data.get("type") in ["class", "function", "method"]
                    and any(
                        word in component_name.lower()
                        for word in question_words
                    )
                ):
                    relevant_files.append(file_data)
                    break

        if not relevant_files:
            return source_files[:3]

        return relevant_files
    
