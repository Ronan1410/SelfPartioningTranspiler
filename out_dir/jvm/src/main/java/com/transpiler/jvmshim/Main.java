package com.transpiler.jvmshim;
public class Main {
    public static int addInt(int a, int b) { return a + b; }
    public static void main(String[] args) {
        System.out.println("[JVM] jvmshim demo");
        System.out.println("addInt(2, 3) = " + addInt(2, 3));
    }
}
