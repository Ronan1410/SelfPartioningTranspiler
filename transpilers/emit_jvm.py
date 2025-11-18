from core.utils import expr_to_str

def map_type(t): return {"int":"int","float":"double","bool":"boolean","string":"String"}.get(t, "int")

def emit_fn(fn):
    args = ", ".join(f"{map_type(t)} {n}" for n, t in fn.args)
    ret = map_type(fn.returns) if fn.returns else "void"
    lines = [f"public static {ret} {fn.name}({args}) {{"]

    for stmt in fn.body:
        lines.extend(emit_stmt(stmt))
    lines.append("}")
    return "\n".join(lines)

def emit_stmt(stmt):
    import ast
    k, d = stmt.kind, stmt.data
    if k == "Return": return [f"    return {expr_to_str(d['expr'])};"]
    if k == "Assign": return [f"    var {expr_to_str(d['target'])} = {expr_to_str(d['value'])};"]
    if k == "Expr":
        if isinstance(d["expr"], ast.Call) and expr_to_str(d["expr"].func) == "print":
            args = ", ".join(expr_to_str(a) for a in d["expr"].args)
            return [f"    System.out.println({args});"]
        return [f"    {expr_to_str(d['expr'])};"]
    if k == "If":
        cond = expr_to_str(d["test"])
        out = [f"    if ({cond}) {{"] + indent_all([emit_stmt(s) for s in d["body"]])
        if d["orelse"]:
            out += ["    } else {"] + indent_all([emit_stmt(s) for s in d["orelse"]])
        out += ["    }"]
        return flatten(out)
    if k == "For":
        it, t = d["iter"], d["target"]
        if isinstance(it, ast.Call) and expr_to_str(it.func) == "range" and len(it.args) == 1:
            n = expr_to_str(it.args[0]); var = expr_to_str(t)
            return flatten([f"    for (int {var}=0; {var}<{n}; ++{var}) {{"] + indent_all([emit_stmt(s) for s in d["body"]]) + ["    }"])
        return ["    // unsupported for-loop"]
    if k == "While":
        cond = expr_to_str(d["test"])
        return flatten([f"    while ({cond}) {{"] + indent_all([emit_stmt(s) for s in d["body"]]) + ["    }"])
    return ["    // unsupported stmt"]

def emit_class(functions, class_name="App"):
    out = ["// Auto-generated Java", f"public class {class_name} {{", ""]
    for fn in functions:
        out.append("    " + emit_fn(fn).replace("\n", "\n    "))
        out.append("")
    out.append("}")
    return "\n".join(out)

def indent_all(blocks):
    out=[]
    for b in blocks:
        for line in b: out.append("    " + line)
    return out

def flatten(xs):
    out=[]
    for x in xs:
        if isinstance(x, list): out.extend(x)
        else: out.append(x)
    return out