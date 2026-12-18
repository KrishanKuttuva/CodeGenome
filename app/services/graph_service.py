
import networkx as nx


class CodeKnowledgeGraph:

    def __init__(self):
        self.graph = nx.DiGraph()

    def build_graph(self, analyzed_files):

        self.graph.clear()

        for file_data in analyzed_files:

            file_path = file_data["file"]

            # Create file node
            self.graph.add_node(
                file_path,
                type="file"
            )

            # Create class nodes
            for class_data in file_data["classes"]:

                class_name = class_data["name"]
                class_id = f"{file_path}::{class_name}"

                self.graph.add_node(
                    class_id,
                    type="class",
                    name=class_name,
                    line=class_data["line"]
                )

                self.graph.add_edge(
                    file_path,
                    class_id,
                    relation="DEFINES"
                )

                # Create method nodes
                for method in class_data["methods"]:

                    method_name = method["name"]
                    method_id = f"{class_id}::{method_name}"

                    self.graph.add_node(
                        method_id,
                        type="method",
                        name=method_name,
                        line=method["line"],
                        parameters=method["parameters"]
                    )

                    self.graph.add_edge(
                        class_id,
                        method_id,
                        relation="CONTAINS"
                    )

            # Create standalone function nodes
            for function in file_data["functions"]:

                function_name = function["name"]
                function_id = f"{file_path}::{function_name}"

                self.graph.add_node(
                    function_id,
                    type="function",
                    name=function_name,
                    line=function["line"],
                    parameters=function["parameters"]
                )

                self.graph.add_edge(
                    file_path,
                    function_id,
                    relation="DEFINES"
                )

            # Create import nodes
            for imported_module in file_data["imports"]:

                import_id = f"IMPORT::{imported_module}"

                self.graph.add_node(
                    import_id,
                    type="import",
                    name=imported_module
                )

                self.graph.add_edge(
                    file_path,
                    import_id,
                    relation="IMPORTS"
                )

        return self.graph

    def get_graph_statistics(self):

        return {
            "total_nodes": self.graph.number_of_nodes(),
            "total_edges": self.graph.number_of_edges(),
            "files": sum(
                1 for _, data in self.graph.nodes(data=True)
                if data["type"] == "file"
            ),
            "classes": sum(
                1 for _, data in self.graph.nodes(data=True)
                if data["type"] == "class"
            ),
            "functions": sum(
                1 for _, data in self.graph.nodes(data=True)
                if data["type"] == "function"
            ),
            "methods": sum(
                1 for _, data in self.graph.nodes(data=True)
                if data["type"] == "method"
            ),
            "imports": sum(
                1 for _, data in self.graph.nodes(data=True)
                if data["type"] == "import"
            )
        }
