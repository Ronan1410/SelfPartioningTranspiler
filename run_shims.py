import subprocess
import pathlib

OUT_DIR = pathlib.Path("C:/transpiler/out_dir")

def run_cmd(cmd, cwd=None):
    try:
        result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=True)
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        return f"ERROR: {e.stderr.strip()}"
    except FileNotFoundError:
        return "ERROR: Executable not found"

def run_rust():
    exe = OUT_DIR / "native" / "rust" / "target" / "release" / "rustshim.exe"
    return run_cmd([str(exe)], cwd=exe.parent)

def run_cpp():
    exe = OUT_DIR / "native" / "cpp" / "cppshim.exe"
    return run_cmd([str(exe)], cwd=exe.parent)

def run_go():
    exe = OUT_DIR / "native" / "go" / "goshim.exe"
    return run_cmd([str(exe)], cwd=exe.parent)

def run_jvm():
    jar = OUT_DIR / "jvm" / "target" / "jvmshim-1.0-SNAPSHOT.jar "
    return run_cmd(["java", "-jar", str(jar)], cwd=jar.parent)

def main():
    results = {
        "Rust": run_rust(),
        "C++": run_cpp(),
        "Go": run_go(),
        "JVM": run_jvm(),
    }

    print("\n=== Shim Outputs ===")
    for lang, output in results.items():
        print(f"\n[{lang}]")
        print(output)

    print("\n=== Summary Table ===")
    print(f"{'Language':<8} | {'Status':<10}")
    print("-" * 22)
    for lang, output in results.items():
        status = "✅ Success" if not output.startswith("ERROR") else "❌ Failed"
        print(f"{lang:<8} | {status:<10}")

if __name__ == "__main__":
    main()

#End of main code