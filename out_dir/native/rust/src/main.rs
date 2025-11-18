fn add_int(a: i32, b: i32) -> i32 {
    a + b
}

fn main() {
    println!("[Rust] rustshim demo");
    println!("add_int(2, 3) = {}", add_int(2, 3));
}