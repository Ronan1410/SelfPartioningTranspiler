import ast
from pathlib import Path

def read_source(path: Path) -> str:
    return path.read_text(encoding="utf-8")

def strip_comments(src: str) -> str:
    # Simple comment stripper (doesn’t touch strings)
    lines = []
    for line in src.splitlines():
        if "#" in line:
            i = line.find("#")
            line = line[:i]
        lines.append(line.rstrip())
    return "\n".join(lines)

def parse_to_ast(src: str) -> ast.AST:
    return ast.parse(src)

def normalize(src: str) -> str:
    # Placeholder for formatting normalization
    return src