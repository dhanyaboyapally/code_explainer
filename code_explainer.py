#!/usr/bin/env python3
"""
Code Explainer - Line by Line Code Analysis Tool
Supports C, C++, and Python with detailed explanations
"""

import re
import sys
from typing import List, Dict, Tuple
from enum import Enum

class Language(Enum):
    C = "c"
    CPP = "cpp"
    PYTHON = "python"

class CodeExplainer:
    def __init__(self):
        self.language = None
        self.variables = {}
        self.functions = {}
        self.includes = []
        self.indentation_level = 0
        
    def detect_language(self, code: str) -> Language:
        """Auto-detect programming language based on code patterns"""
        # Check for Python-specific patterns
        if re.search(r'^\s*def\s+\w+\s*\(', code, re.MULTILINE) or \
           re.search(r'^\s*import\s+\w+', code, re.MULTILINE) or \
           re.search(r'^\s*from\s+\w+\s+import', code, re.MULTILINE) or \
           re.search(r'^\s*print\s*\(', code, re.MULTILINE):
            return Language.PYTHON
            
        # Check for C++ specific patterns
        if re.search(r'#include\s*<iostream>', code) or \
           re.search(r'std::', code) or \
           re.search(r'cout\s*<<', code) or \
           re.search(r'cin\s*>>', code):
            return Language.CPP
            
        # Check for C patterns (headers, main function)
        if re.search(r'#include\s*<stdio\.h>', code) or \
           re.search(r'printf\s*\(', code) or \
           re.search(r'scanf\s*\(', code):
            return Language.C
            
        # Default fallback based on file extension hints in comments
        if '// C++' in code or '/* C++ */' in code:
            return Language.CPP
        elif '// C' in code or '/* C */' in code:
            return Language.C
        else:
            return Language.PYTHON  # Default to Python
    
    def analyze_line(self, line: str, line_num: int) -> str:
        """Analyze a single line of code and return explanation"""
        stripped = line.strip()
        if not stripped or stripped.startswith('//') or stripped.startswith('#') and self.language == Language.PYTHON:
            return self._explain_comment(stripped)
            
        if self.language == Language.PYTHON:
            return self._analyze_python_line(stripped, line_num)
        elif self.language == Language.CPP:
            return self._analyze_cpp_line(stripped, line_num)
        elif self.language == Language.C:
            return self._analyze_c_line(stripped, line_num)
    
    def _explain_comment(self, line: str) -> str:
        """Explain comment lines"""
        if not line:
            return "Empty line - used for code readability and organization"
        elif line.startswith('//') or line.startswith('#'):
            return f"Comment: {line} - This is documentation/explanation text ignored by compiler"
        elif line.startswith('/*') or line.startswith('"""'):
            return "Multi-line comment start - Documentation block begins"
        elif line.endswith('*/') or line.endswith('"""'):
            return "Multi-line comment end - Documentation block ends"
        return "Comment or documentation line"
    
    def _analyze_python_line(self, line: str, line_num: int) -> str:
        """Analyze Python code line"""
        explanations = []
        
        # Import statements
        if line.startswith('import ') or line.startswith('from '):
            module = re.search(r'import\s+(\w+)', line)
            if module:
                self.includes.append(module.group(1))
                explanations.append(f"Importing module '{module.group(1)}' to use its functions and classes")
        
        # Function definitions
        elif line.startswith('def '):
            func_match = re.search(r'def\s+(\w+)\s*\((.*?)\):', line)
            if func_match:
                func_name, params = func_match.groups()
                self.functions[func_name] = params
                explanations.append(f"Defining function '{func_name}' with parameters: {params or 'none'}")
        
        # Class definitions
        elif line.startswith('class '):
            class_match = re.search(r'class\s+(\w+)', line)
            if class_match:
                explanations.append(f"Defining class '{class_match.group(1)}' - a blueprint for creating objects")
        
        # Variable assignments
        elif '=' in line and not line.startswith('if') and not line.startswith('elif'):
            var_match = re.search(r'(\w+)\s*=\s*(.+)', line)
            if var_match:
                var_name, value = var_match.groups()
                self.variables[var_name] = value
                explanations.append(f"Assigning value '{value}' to variable '{var_name}'")
        
        # Control structures
        elif line.startswith('if '):
            condition = line[3:].rstrip(':')
            explanations.append(f"Conditional statement: if {condition} is true, execute following indented code")
        elif line.startswith('elif '):
            condition = line[5:].rstrip(':')
            explanations.append(f"Alternative condition: else if {condition} is true")
        elif line.startswith('else:'):
            explanations.append("Else clause: execute if all previous conditions were false")
        elif line.startswith('for '):
            explanations.append(f"For loop: {line} - iterate through sequence/range")
        elif line.startswith('while '):
            condition = line[6:].rstrip(':')
            explanations.append(f"While loop: repeat following code while {condition} is true")
        
        # Function calls
        elif '(' in line and ')' in line:
            func_call = re.search(r'(\w+)\s*\(', line)
            if func_call:
                func_name = func_call.group(1)
                if func_name == 'print':
                    explanations.append("Print statement: display output to console/terminal")
                elif func_name == 'input':
                    explanations.append("Input statement: get user input from keyboard")
                elif func_name in self.functions:
                    explanations.append(f"Calling user-defined function '{func_name}'")
                else:
                    explanations.append(f"Calling function '{func_name}' - executing predefined code")
        
        # Return statements
        elif line.startswith('return'):
            explanations.append("Return statement: exit function and optionally send back a value")
        
        return " | ".join(explanations) if explanations else f"Python statement: {line}"
    
    def _analyze_cpp_line(self, line: str, line_num: int) -> str:
        """Analyze C++ code line"""
        explanations = []
        
        # Preprocessor directives
        if line.startswith('#include'):
            header = re.search(r'#include\s*[<"](.*?)[>"]', line)
            if header:
                self.includes.append(header.group(1))
                explanations.append(f"Including header file '{header.group(1)}' for library functions")
        elif line.startswith('#define'):
            explanations.append("Preprocessor macro definition - creates a constant or code replacement")
        
        # Namespace
        elif line.startswith('using namespace'):
            ns = re.search(r'using namespace\s+(\w+)', line)
            if ns:
                explanations.append(f"Using namespace '{ns.group(1)}' - allows direct use of its functions")
        
        # Function definitions
        elif re.search(r'\w+\s+\w+\s*\([^)]*\)\s*{', line):
            func_match = re.search(r'(\w+)\s+(\w+)\s*\(([^)]*)\)', line)
            if func_match:
                return_type, func_name, params = func_match.groups()
                self.functions[func_name] = params
                explanations.append(f"Function '{func_name}' returning '{return_type}' with parameters: {params or 'none'}")
        
        # Variable declarations
        elif re.search(r'^\s*(int|float|double|char|string|bool)\s+\w+', line):
            var_match = re.search(r'(int|float|double|char|string|bool)\s+(\w+)', line)
            if var_match:
                data_type, var_name = var_match.groups()
                self.variables[var_name] = data_type
                explanations.append(f"Declaring variable '{var_name}' of type '{data_type}'")
        
        # Input/Output
        elif 'cout' in line:
            explanations.append("Output statement: printing data to console using cout")
        elif 'cin' in line:
            explanations.append("Input statement: reading data from user using cin")
        
        # Control structures
        elif line.startswith('if'):
            explanations.append("Conditional statement: execute code block if condition is true")
        elif line.startswith('else'):
            explanations.append("Else clause: execute if condition was false")
        elif line.startswith('for'):
            explanations.append("For loop: iterate with initialization, condition, and increment")
        elif line.startswith('while'):
            explanations.append("While loop: repeat code block while condition remains true")
        
        # Braces and semicolons
        elif line == '{':
            explanations.append("Opening brace: starts a code block")
        elif line == '}':
            explanations.append("Closing brace: ends a code block")
        elif line.endswith(';'):
            explanations.append("Statement terminator: semicolon marks end of instruction")
        
        return " | ".join(explanations) if explanations else f"C++ statement: {line}"
    
    def _analyze_c_line(self, line: str, line_num: int) -> str:
        """Analyze C code line"""
        explanations = []
        
        # Preprocessor directives
        if line.startswith('#include'):
            header = re.search(r'#include\s*[<"](.*?)[>"]', line)
            if header:
                self.includes.append(header.group(1))
                explanations.append(f"Including header '{header.group(1)}' for standard library functions")
        elif line.startswith('#define'):
            explanations.append("Macro definition: creating a constant or code replacement")
        
        # Function definitions
        elif re.search(r'\w+\s+\w+\s*\([^)]*\)\s*{', line):
            func_match = re.search(r'(\w+)\s+(\w+)\s*\(([^)]*)\)', line)
            if func_match:
                return_type, func_name, params = func_match.groups()
                self.functions[func_name] = params
                if func_name == 'main':
                    explanations.append("Main function: program entry point where execution begins")
                else:
                    explanations.append(f"Function '{func_name}' returning '{return_type}' with parameters: {params or 'none'}")
        
        # Variable declarations
        elif re.search(r'^\s*(int|float|double|char)\s+\w+', line):
            var_match = re.search(r'(int|float|double|char)\s+(\w+)', line)
            if var_match:
                data_type, var_name = var_match.groups()
                self.variables[var_name] = data_type
                explanations.append(f"Declaring variable '{var_name}' of type '{data_type}' (allocating memory)")
        
        # Input/Output functions
        elif 'printf' in line:
            explanations.append("Printf: formatted output function to display text/variables to console")
        elif 'scanf' in line:
            explanations.append("Scanf: formatted input function to read data from user")
        elif 'getchar' in line:
            explanations.append("Getchar: read single character from input")
        elif 'putchar' in line:
            explanations.append("Putchar: output single character to console")
        
        # Control structures
        elif line.startswith('if'):
            explanations.append("If statement: conditional execution based on boolean expression")
        elif line.startswith('else'):
            explanations.append("Else clause: alternative execution path when if condition is false")
        elif line.startswith('for'):
            explanations.append("For loop: controlled iteration with initialization, condition, and increment")
        elif line.startswith('while'):
            explanations.append("While loop: repeat code block as long as condition is true")
        elif line.startswith('do'):
            explanations.append("Do-while loop: execute code block at least once, then repeat while condition is true")
        
        # Memory and pointers
        elif '*' in line and not line.startswith('/*'):
            explanations.append("Pointer operation: working with memory addresses")
        elif '&' in line:
            explanations.append("Address operator: getting memory address of variable")
        
        # Return statement
        elif line.startswith('return'):
            explanations.append("Return statement: exit function and optionally return a value")
        
        # Braces and semicolons
        elif line == '{':
            explanations.append("Opening brace: beginning of code block/scope")
        elif line == '}':
            explanations.append("Closing brace: end of code block/scope")
        elif line.endswith(';'):
            explanations.append("Semicolon: statement terminator in C")
        
        return " | ".join(explanations) if explanations else f"C statement: {line}"
    
    def explain_code(self, code: str, language: str = None) -> str:
        """Main function to explain code line by line"""
        if language:
            try:
                self.language = Language(language.lower())
            except ValueError:
                print(f"Unsupported language: {language}. Auto-detecting...")
                self.language = self.detect_language(code)
        else:
            self.language = self.detect_language(code)
        
        lines = code.split('\n')
        explanations = []
        
        explanations.append(f"=== CODE EXPLANATION ({self.language.value.upper()}) ===\n")
        
        for i, line in enumerate(lines, 1):
            if line.strip():  # Skip empty lines in output
                explanation = self.analyze_line(line, i)
                explanations.append(f"Line {i:2d}: {line}")
                explanations.append(f"         → {explanation}\n")
        
        # Summary section
        explanations.append("=== SUMMARY ===")
        if self.includes:
            explanations.append(f"Libraries/Headers used: {', '.join(self.includes)}")
        if self.functions:
            explanations.append(f"Functions defined: {', '.join(self.functions.keys())}")
        if self.variables:
            explanations.append(f"Variables declared: {', '.join(self.variables.keys())}")
        
        return '\n'.join(explanations)

def main():
    """Interactive code explainer"""
    explainer = CodeExplainer()
    
    print("=== CODE EXPLAINER ===")
    print("Supports: C, C++, Python")
    print("Enter your code (type 'END' on a new line to finish):")
    print("Or specify language with: --lang c|cpp|python")
    
    # Check for command line arguments
    language = None
    if len(sys.argv) > 2 and sys.argv[1] == '--lang':
        language = sys.argv[2]
    
    # Read code input
    code_lines = []
    while True:
        try:
            line = input()
            if line.strip() == 'END':
                break
            code_lines.append(line)
        except EOFError:
            break
    
    code = '\n'.join(code_lines)
    
    if not code.strip():
        print("No code provided!")
        return
    
    # Explain the code
    explanation = explainer.explain_code(code, language)
    print("\n" + explanation)

if __name__ == "__main__":
    main()