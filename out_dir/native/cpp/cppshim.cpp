#include <iostream>
int add_int(int a, int b) { return a + b; }
int main() {
    std::cout << "[C++] cppshim demo\n";
    std::cout << "add_int(2, 3) = " << add_int(2, 3) << std::endl;
    return 0;
}
