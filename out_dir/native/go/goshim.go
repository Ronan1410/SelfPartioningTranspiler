package main
import "fmt"
func addInt(a, b int) int { return a + b }
func main() {
    fmt.Println("[Go] goshim demo")
    fmt.Printf("addInt(2, 3) = %d\n", addInt(2, 3))
}
