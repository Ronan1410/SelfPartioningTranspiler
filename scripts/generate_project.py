import os
import sys
from pathlib import Path

def write_file(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def main():
    if len(sys.argv) < 3:
        print("Usage: python scripts/generate_project.py <input> <out_dir>")
        sys.exit(1)

    input_file = Path(sys.argv[1])
    out_dir = Path(sys.argv[2])

    print(f"Generating project scaffold in {out_dir}...")

    # Rust
    rust_dir = out_dir / "native" / "rust"
    write_file(rust_dir / "Cargo.toml", """[package]
name = "polyshim"
version = "0.1.0"
edition = "2021"

[lib]
name = "polyshim"
path = "src/lib.rs"
crate-type = ["rlib"]
""")
    write_file(rust_dir / "src" / "lib.rs", """pub fn add_i32(a: i32, b: i32) -> i32 { a + b }
pub fn add_f64(a: f64, b: f64) -> f64 { a + b }
""")

    # C++
    cpp_dir = out_dir / "native" / "cpp"
    write_file(cpp_dir / "cppshim.cpp", """#include <iostream>
int add_int(int a, int b) { return a + b; }
int main() {
    std::cout << "[C++] cppshim demo\\n";
    std::cout << "add_int(2, 3) = " << add_int(2, 3) << std::endl;
    return 0;
}
""")

    # Go
    go_dir = out_dir / "native" / "go"
    write_file(go_dir / "goshim.go", """package main
import "fmt"
func addInt(a, b int) int { return a + b }
func main() {
    fmt.Println("[Go] goshim demo")
    fmt.Printf("addInt(2, 3) = %d\\n", addInt(2, 3))
}
""")

    # JVM (Maven)
    jvm_dir = out_dir / "jvm"
    write_file(jvm_dir / "pom.xml", """<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0
                             https://maven.apache.org/xsd/maven-4.0.0.xsd">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.transpiler</groupId>
  <artifactId>jvmshim</artifactId>
  <version>1.0-SNAPSHOT</version>
  <properties>
    <maven.compiler.source>17</maven.compiler.source>
    <maven.compiler.target>17</maven.compiler.target>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-jar-plugin</artifactId>
        <version>3.3.0</version>
        <configuration>
          <archive>
            <manifest>
              <mainClass>com.transpiler.jvmshim.Main</mainClass>
            </manifest>
          </archive>
        </configuration>
      </plugin>
    </plugins>
  </build>
</project>
""")
    write_file(jvm_dir / "src" / "main" / "java" / "com" / "transpiler" / "jvmshim" / "Main.java", """package com.transpiler.jvmshim;
public class Main {
    public static int addInt(int a, int b) { return a + b; }
    public static void main(String[] args) {
        System.out.println("[JVM] jvmshim demo");
        System.out.println("addInt(2, 3) = " + addInt(2, 3));
    }
}
""")

    print("✅ Project scaffold generated successfully.")

if __name__ == "__main__":
    main()