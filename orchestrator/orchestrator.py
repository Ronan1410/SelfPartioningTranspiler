from pathlib import Path
import subprocess, sys, os

ROOT = Path(__file__).resolve().parents[1]   # C:\transpiler
OUT_DIR = ROOT / "out_dir"

def run(cmd, cwd=None):
    print(f"\n=== Running: {' '.join(map(str, cmd))} === (in {cwd})")
    subprocess.run(cmd, cwd=cwd, check=True)

def build_rust():
    rust_dir = OUT_DIR / "native" / "rust"
    if not rust_dir.exists():
        print(f"Rust directory missing: {rust_dir}")
        return
    if not (rust_dir / "Cargo.toml").exists():
        run(["cargo", "init", "--lib"], cwd=rust_dir)
    run(["cargo", "build", "--release"], cwd=rust_dir)

def build_cpp():
    cpp_dir = OUT_DIR / "native" / "cpp"
    src = cpp_dir / "cppshim.cpp"
    exe = cpp_dir / "cppshim.exe"
    if src.exists():
        run(["g++", str(src), "-o", str(exe), "-mconsole"], cwd=cpp_dir)

def build_go():
    go_dir = OUT_DIR / "native" / "go"
    src = go_dir / "goshim.go"
    exe = go_dir / "goshim.exe"
    if src.exists():
        run(["go", "build", "-o", str(exe), str(src)], cwd=go_dir)

def build_jvm():
    jvm_dir = OUT_DIR / "jvm"
    run(["cmd", "/c", "mvn", "package"], cwd=jvm_dir)
def main():
    build_rust()
    build_cpp()
    build_go()
    build_jvm()
    print("\n=== All builds complete! ===")

if __name__ == "__main__":
    main()