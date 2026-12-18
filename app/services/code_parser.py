
import ast


class RelationshipVisitor(ast.NodeVisitor):

    def __init__(self):
        self.scope = []
        self.calls = []

    def visit_ClassDef(self, node):
        self.scope.append(node.name)
        self.generic_visit(node)
        self.scope.pop()

    def visit_FunctionDef(self, node):
        self.scope.append(node.name)
        self.generic_visit(node)
        self.scope.pop()

    def visit_AsyncFunctionDef(self, node):
        self.scope.append(node.name)
        self.generic_visit(node)
        self.scope.pop()

    def visit_Call(self, node):

        if isinstance(node.func, ast.Name):
            called_function = node.func.id

        elif isinstance(node.func, ast.Attribute):
            called_function = ast.unparse(node.func)

        else:
            called_function = ast.unparse(node.func)

        caller = ".".join(self.scope) if self.scope else "<module>"

        self.calls.append({
            "caller": caller,
            "callee": called_function,
            "line": node.lineno
        })

        self.generic_visit(node)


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
                "imports": [],
                "calls": []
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
                    "bases": [
                        ast.unparse(base) for base in node.bases
                    ],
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

        visitor = RelationshipVisitor()
        visitor.visit(tree)

        return {
            "file": file_path,
            "classes": classes,
            "functions": functions,
            "imports": sorted(set(imports)),
            "calls": visitor.calls
        }
