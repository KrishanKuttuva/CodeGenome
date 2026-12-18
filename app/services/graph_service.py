
import networkx as nx


class CodeKnowledgeGraph:

    def __init__(self):
        self.graph = nx.DiGraph()

    def build_graph(self, analyzed_files):

        self.graph.clear()

        class_index = {}
        function_index = {}
        method_index = {}

        # PASS 1: Register files and code components

        for file_data in analyzed_files:

            file_path = file_data["file"]

            self.graph.add_node(
                file_path,
                type="file"
            )

            for class_data in file_data["classes"]:

                class_name = class_data["name"]
                class_id = f"{file_path}::{class_name}"

                self.graph.add_node(
                    class_id,
                    type="class",
                    name=class_name,
                    line=class_data["line"],
                    bases=class_data.get("bases", []),
                    file=file_path
                )

                self.graph.add_edge(
                    file_path,
                    class_id,
                    relation="DEFINES"
                )

                class_index.setdefault(class_name, []).append(class_id)

                for method in class_data["methods"]:

                    method_name = method["name"]
                    method_id = f"{class_id}::{method_name}"

                    self.graph.add_node(
                        method_id,
                        type="method",
                        name=method_name,
                        line=method["line"],
                        parameters=method["parameters"],
                        file=file_path,
                        owner=class_name
                    )

                    self.graph.add_edge(
                        class_id,
                        method_id,
                        relation="CONTAINS"
                    )

                    method_index.setdefault(method_name, []).append(
                        method_id
                    )

            for function in file_data["functions"]:

                function_name = function["name"]
                function_id = f"{file_path}::{function_name}"

                self.graph.add_node(
                    function_id,
                    type="function",
                    name=function_name,
                    line=function["line"],
                    parameters=function["parameters"],
                    file=file_path
                )

                self.graph.add_edge(
                    file_path,
                    function_id,
                    relation="DEFINES"
                )

                function_index.setdefault(function_name, []).append(
                    function_id
                )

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

        # PASS 2: Resolve inheritance and function calls

        for file_data in analyzed_files:

            file_path = file_data["file"]

            # Class inheritance

            for class_data in file_data["classes"]:

                class_id = f"{file_path}::{class_data['name']}"

                for base in class_data.get("bases", []):

                    base_name = base.split(".")[-1]
                    candidates = class_index.get(base_name, [])

                    if len(candidates) == 1:
                        base_id = candidates[0]
                    else:
                        base_id = f"EXTERNAL_CLASS::{base}"

                        self.graph.add_node(
                            base_id,
                            type="external_class",
                            name=base
                        )

                    self.graph.add_edge(
                        class_id,
                        base_id,
                        relation="INHERITS"
                    )

            
            # Function and method calls

            for call in file_data.get("calls", []):

                caller = call["caller"]
                callee = call["callee"]

                if caller == "<module>":
                    caller_id = file_path
                else:
                    caller_id = (
                        f"{file_path}::" + "::".join(caller.split("."))
                    )

                if not self.graph.has_node(caller_id):
                    continue

                target_id = None

                # Resolve self.method() calls
                if callee.startswith("self."):
                    scope_parts = caller.split(".")

                    if len(scope_parts) >= 2:
                        class_name = scope_parts[0]
                        method_name = callee.split(".")[-1]

                        target_id = (
                            f"{file_path}::{class_name}::{method_name}"
                        )

                # Resolve Class.method() calls
                elif "." in callee:
                    parts = callee.split(".")

                    if len(parts) == 2:
                        class_name, method_name = parts

                        candidates = [
                            method_id
                            for method_id in method_index.get(method_name, [])
                            if f"::{class_name}::" in method_id
                        ]

                        if len(candidates) == 1:
                            target_id = candidates[0]

                # Resolve ordinary function calls
                else:
                    candidates = function_index.get(callee, [])

                    local_candidates = [
                        candidate for candidate in candidates
                        if candidate.startswith(f"{file_path}::")
                    ]

                    if len(local_candidates) == 1:
                        target_id = local_candidates[0]

                    elif len(candidates) == 1:
                        target_id = candidates[0]

                if target_id is None:
                    target_id = (
                        f"UNRESOLVED_CALL::{file_path}::{callee}"
                    )

                    self.graph.add_node(
                        target_id,
                        type="unresolved_call",
                        name=callee
                    )

                self.graph.add_edge(
                    caller_id,
                    target_id,
                    relation="CALLS",
                    line=call["line"]
                )

        return self.graph
    
    def get_graph_statistics(self):

        return {
            "total_nodes": self.graph.number_of_nodes(),
            "total_edges": self.graph.number_of_edges(),

            "files": sum(
                1 for _, data in self.graph.nodes(data=True)
                if data.get("type") == "file"
            ),

            "classes": sum(
                1 for _, data in self.graph.nodes(data=True)
                if data.get("type") == "class"
            ),

            "functions": sum(
                1 for _, data in self.graph.nodes(data=True)
                if data.get("type") == "function"
            ),

            "methods": sum(
                1 for _, data in self.graph.nodes(data=True)
                if data.get("type") == "method"
            ),

            "imports": sum(
                1 for _, data in self.graph.nodes(data=True)
                if data.get("type") == "import"
            ),

            "calls": sum(
                1 for _, _, data in self.graph.edges(data=True)
                if data.get("relation") == "CALLS"
            ),

            "inheritance": sum(
                1 for _, _, data in self.graph.edges(data=True)
                if data.get("relation") == "INHERITS"
            ),

            "unresolved_calls": sum(
                1 for _, data in self.graph.nodes(data=True)
                if data.get("type") == "unresolved_call"
            ),

            "external_classes": sum(
                1 for _, data in self.graph.nodes(data=True)
                if data.get("type") == "external_class"
            ),

            "defined_components": sum(
                1 for _, _, data in self.graph.edges(data=True)
                if data.get("relation") == "DEFINES"
            )
        }