import ast

def infer_literal_type(node):
    if isinstance(node, ast.Constant):
        v = node.value
        if isinstance(v, bool): return "bool"
        if isinstance(v, int): return "int"
        if isinstance(v, float): return "float"
        if isinstance(v, str): return "string"
    return None

def default_type():
    return "int"

def binop_to_str(op):
    return {
        ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/",
        ast.Mod: "%", ast.Pow: "**"
    }.get(type(op), "?")

def unop_to_str(op):
    return {ast.UAdd: "+", ast.USub: "-", ast.Not: "!"}.get(type(op), "?")

def cmpop_to_str(op):
    return {
        ast.Eq: "==", ast.NotEq: "!=", ast.Lt: "<", ast.LtE: "<=",
        ast.Gt: ">", ast.GtE: ">=", ast.In: "in", ast.NotIn: "not in"
    }.get(type(op), "??")

def expr_to_str(node):
    import ast as _ast
    if isinstance(node, _ast.Constant):
        v = node.value
        if isinstance(v, str): return f"\"{v}\""
        if isinstance(v, bool): return "true" if v else "false"
        return str(v)
    if isinstance(node, _ast.Name):
        return node.id
    if isinstance(node, _ast.BinOp):
        return f"({expr_to_str(node.left)} {binop_to_str(node.op)} {expr_to_str(node.right)})"
    if isinstance(node, _ast.UnaryOp):
        return f"{unop_to_str(node.op)}{expr_to_str(node.operand)}"
    if isinstance(node, _ast.Call):
        fn = expr_to_str(node.func)
        args = ", ".join(expr_to_str(a) for a in node.args)
        return f"{fn}({args})"
    if isinstance(node, _ast.Compare):
        left = expr_to_str(node.left)
        comps = [f"{cmpop_to_str(o)} {expr_to_str(r)}" for o, r in zip(node.ops, node.comparators)]
        return f"{left} " + " ".join(comps)
    if node is None:
        return ""
    return f"/* unsupported expr: {type(node).__name__} */"