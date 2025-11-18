import ast
from typing import Dict, Any

def load_rule_config() -> Dict[str, Any]:
    # Hard-coded rules; you can externalize to rules.json later
    return {
        "rust": {
            "name_prefix": ["math_", "calc_", "matrix_", "fft_", "vector_"],
            "imports": ["math", "numpy"],
            "ops": ["+", "-", "*", "/", "%", "**"]
        },
        "cpp": {
            "name_prefix": ["sys_", "native_", "mem_", "file_"],
            "imports": ["os", "sys", "subprocess"],
            "calls": ["open(", "read(", "write(", "close("]
        },
        "go": {
            "name_prefix": ["string_", "text_", "token_", "net_"],
            "imports": ["re", "json"],
            "calls": ["split(", "join(", "encode(", "decode("]
        },
        "java": {
            "name_exact": ["main", "run", "app"],
            "name_prefix": ["k_"],
            "class_like": True
        }
    }

def classify_function(fn: ast.FunctionDef, module_src: str) -> str:
    cfg = load_rule_config()
    name = fn.name.lower()
    src = module_src

    def match_name_prefix(prefixes):
        return any(name.startswith(p) for p in prefixes)

    def has_import(mod):
        return f"import {mod}" in src or f"from {mod} import" in src

    def body_contains(words):
        # Loose text-based match (safe heuristic)
        fn_src = ast.get_source_segment(src, fn) or ""
        return any(w in fn_src for w in words)

    # Rust
    if match_name_prefix(cfg["rust"]["name_prefix"]) or any(has_import(m) for m in cfg["rust"]["imports"]) or body_contains(cfg["rust"]["ops"]):
        return "rust"

    # C++
    if match_name_prefix(cfg["cpp"]["name_prefix"]) or any(has_import(m) for m in cfg["cpp"]["imports"]) or body_contains(cfg["cpp"]["calls"]):
        return "cpp"

    # Go
    if match_name_prefix(cfg["go"]["name_prefix"]) or any(has_import(m) for m in cfg["go"]["imports"]) or body_contains(cfg["go"]["calls"]):
        return "go"

    # JVM
    if name in cfg["java"]["name_exact"] or match_name_prefix(cfg["java"]["name_prefix"]):
        return "java"

    # Fallback: if function has many calls (controller-like), lean JVM
    call_count = sum(isinstance(n, ast.Call) for n in ast.walk(fn))
    if call_count >= 5:
        return "java"

    # Final fallback
    return "java"