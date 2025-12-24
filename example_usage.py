#!/usr/bin/env python3
"""
Example usage of the Code Explainer tool
"""

from code_explainer import CodeExplainer

def demo_python_code():
    """Demo with Python code"""
    python_code = '''
import math

def calculate_area(radius):
    area = math.pi * radius ** 2
    return area

radius = float(input("Enter radius: "))
result = calculate_area(radius)
print(f"Area of circle: {result}")
'''
    
    explainer = CodeExplainer()
    explanation = explainer.explain_code(python_code, "python")
    print(explanation)
    print("\n" + "="*50 + "\n")

def demo_cpp_code():
    """Demo with C++ code"""
    cpp_code = '''
#include <iostream>
using namespace std;

int main() {
    int num1, num2;
    cout << "Enter two numbers: ";
    cin >> num1 >> num2;
    int sum = num1 + num2;
    cout << "Sum: " << sum << endl;
    return 0;
}
'''
    
    explainer = CodeExplainer()
    explanation = explainer.explain_code(cpp_code, "cpp")
    print(explanation)
    print("\n" + "="*50 + "\n")

def demo_c_code():
    """Demo with C code"""
    c_code = '''
#include <stdio.h>

int factorial(int n) {
    if (n <= 1)
        return 1;
    return n * factorial(n - 1);
}

int main() {
    int num;
    printf("Enter a number: ");
    scanf("%d", &num);
    printf("Factorial: %d\\n", factorial(num));
    return 0;
}
'''
    
    explainer = CodeExplainer()
    explanation = explainer.explain_code(c_code, "c")
    print(explanation)

if __name__ == "__main__":
    print("=== PYTHON CODE DEMO ===")
    demo_python_code()
    
    print("=== C++ CODE DEMO ===")
    demo_cpp_code()
    
    print("=== C CODE DEMO ===")
    demo_c_code()