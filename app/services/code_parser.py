
import ast


class PythonCodeParser:

    def parse_file(self, file_path: str, source_code: str):

        try:
            tree = ast.parse(source_code)
        except SyntaxError as error:
            return {
                "file": file_path,
                "error": str(error),
                "classes": [],
                "functions": [],
                "imports": []
            }

        classes = []
        functions = []
        imports = []

        for node in ast.iter_child_nodes(tree):

            if isinstance(node, ast.ClassDef):

                methods = []

                for child in node.body:

                    if isinstance(
                        child,
                        (ast.FunctionDef, ast.AsyncFunctionDef)
                    ):
                        methods.append({
                            "name": child.name,
                            "line": child.lineno,
                            "parameters": [
                                arg.arg for arg in child.args.args
                            ]
                        })

                classes.append({
                    "name": node.name,
                    "line": node.lineno,
                    "methods": methods
                })

            elif isinstance(
                node,
                (ast.FunctionDef, ast.AsyncFunctionDef)
            ):

                functions.append({
                    "name": node.name,
                    "line": node.lineno,
                    "parameters": [
                        arg.arg for arg in node.args.args
                    ]
                })

            elif isinstance(node, ast.Import):

                for alias in node.names:
                    imports.append(alias.name)

            elif isinstance(node, ast.ImportFrom):

                imports.append(node.module or "")

        return {
            "file": file_path,
            "classes": classes,
            "functions": functions,
            "imports": sorted(set(imports))
        }
