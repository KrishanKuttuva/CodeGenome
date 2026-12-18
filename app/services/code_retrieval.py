import ast


class CodeRetrieval:

    def extract_component(self, source_code: str, component_name: str):

        try:
            tree = ast.parse(source_code)
        except SyntaxError:
            return None

        for node in ast.walk(tree):

            if isinstance(
                node,
                (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
            ):
                if node.name == component_name:

                    start_line = node.lineno
                    end_line = node.end_lineno

                    lines = source_code.splitlines()

                    return {
                        "name": component_name,
                        "start_line": start_line,
                        "end_line": end_line,
                        "source_code": "\n".join(
                            lines[start_line - 1:end_line]
                        )
                    }

        return None