
from app.services.github_service import GitHubService
from app.services.source_service import SourceService
from app.services.code_parser import PythonCodeParser
from app.services.graph_service import CodeKnowledgeGraph


class RepositoryAnalyzer:

    def __init__(self):

        self.github_service = GitHubService()
        self.source_service = SourceService()
        self.code_parser = PythonCodeParser()
        self.graph_builder = CodeKnowledgeGraph()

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
