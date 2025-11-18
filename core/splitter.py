import ast
from .ast_builder import walk_functions
from .ir import IRFunction, IRStmt
from .utils import infer_literal_type, default_type
from .rules import classify_function

def to_ir(fn: ast.FunctionDef) -> IRFunction:
    args = []
    for a in fn.args.args:
        t = None
        if a.annotation and isinstance(a.annotation, ast.Name):
            t = a.annotation.id.lower()
        args.append((a.arg, t or default_type()))
    returns = None
    if fn.returns and isinstance(fn.returns, ast.Name):
        returns = fn.returns.id.lower()

    body_nodes = []
    for stmt in fn.body:
        body_nodes.append(ast_to_irstmt(stmt))
    return IRFunction(fn.name, args, returns, body_nodes)

def ast_to_irstmt(stmt: ast.stmt) -> IRStmt:
    import ast as _ast
    if isinstance(stmt, _ast.Return):
        return IRStmt("Return", {"expr": stmt.value})
    if isinstance(stmt, _ast.Assign) and len(stmt.targets) == 1:
        return IRStmt("Assign", {"target": stmt.targets[0], "value": stmt.value})
    if isinstance(stmt, _ast.Expr):
        return IRStmt("Expr", {"expr": stmt.value})
    if isinstance(stmt, _ast.If):
        return IRStmt("If", {
            "test": stmt.test,
            "body": [ast_to_irstmt(s) for s in stmt.body],
            "orelse": [ast_to_irstmt(s) for s in stmt.orelse]
        })
    if isinstance(stmt, _ast.For):
        return IRStmt("For", {"target": stmt.target, "iter": stmt.iter, "body": [ast_to_irstmt(s) for s in stmt.body]})
    if isinstance(stmt, _ast.While):
        return IRStmt("While", {"test": stmt.test, "body": [ast_to_irstmt(s) for s in stmt.body]})
    return IRStmt("Expr", {"expr": _ast.Constant(value=f"/* unsupported {type(stmt).__name__} */")})

def split_module(module_src: str, tree: ast.AST):
    buckets = {"rust": [], "cpp": [], "go": [], "java": []}
    for fn in walk_functions(tree):
        backend = classify_function(fn, module_src)
        buckets[backend].append(to_ir(fn))
    return buckets