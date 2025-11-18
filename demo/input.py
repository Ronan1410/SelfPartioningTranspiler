# Polyshim Input File
# Each task describes a stage in the pipeline, with its target language and code.

tasks = [
    {
        "name": "compute",
        "language": "rust",
        "code": """
fn add_int(a: i32, b: i32) -> i32 { a + b }

fn main() {
    let result = add_int(2, 3);
    println!("{}", result);
}
"""
    },
    {
        "name": "format",
        "language": "cpp",
        "code": """
#include <iostream>
int main() {
    int x;
    std::cin >> x;
    std::cout << "[C++] formatted result: " << x << std::endl;
    return 0;
}
"""
    },
    {
        "name": "write",
        "language": "go",
        "code": """
package main
import (
    "fmt"
    "os"
)

func main() {
    var input string
    fmt.Scanln(&input)
    os.WriteFile("result.txt", []byte(input), 0644)
}
"""
    },
    {
        "name": "display",
        "language": "java",
        "code": """
import java.nio.file.*;

public class JvmShim {
    public static void main(String[] args) throws Exception {
        String content = Files.readString(Path.of("result.txt"));
        System.out.println("[JVM] Final Output: " + content);
    }
}
"""
    }
]