import ast

def walk_functions(tree: ast.AST):
    for node in getattr(tree, "body", []):
        if isinstance(node, ast.FunctionDef):
            yield node