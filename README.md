# Code Explainer - Line by Line Analysis Tool

A comprehensive code analysis tool that explains code line by line for C, C++, and Python programming languages.

## Features

- **Multi-language support**: C, C++, and Python
- **Automatic language detection**: Smart detection based on code patterns
- **Line-by-line explanations**: Detailed breakdown of what each line does
- **Context awareness**: Tracks variables, functions, and imports
- **Interactive mode**: Enter code directly in terminal
- **Batch processing**: Analyze code from files or strings

## Usage

### Interactive Mode
```bash
python3 code_explainer.py
```

### With Language Specification
```bash
python3 code_explainer.py --lang python
python3 code_explainer.py --lang cpp
python3 code_explainer.py --lang c
```

### Programmatic Usage
```python
from code_explainer import CodeExplainer

explainer = CodeExplainer()
explanation = explainer.explain_code(your_code, "python")
print(explanation)
```

## Example Output

For this Python code:
```python
import math
def area(r):
    return math.pi * r ** 2
```

The explainer outputs:
```
=== CODE EXPLANATION (PYTHON) ===

Line  1: import math
         → Importing module 'math' to use its functions and classes

Line  2: def area(r):
         → Defining function 'area' with parameters: r

Line  3:     return math.pi * r ** 2
         → Return statement: exit function and optionally send back a value

=== SUMMARY ===
Libraries/Headers used: math
Functions defined: area
```

## Supported Language Features

### Python
- Import statements
- Function/class definitions
- Variable assignments
- Control structures (if/else, loops)
- Function calls
- Built-in functions (print, input)

### C++
- Preprocessor directives (#include, #define)
- Namespace usage
- Function definitions
- Variable declarations with types
- Input/output (cout, cin)
- Control structures
- STL usage

### C
- Header includes
- Function definitions (including main)
- Variable declarations
- Standard I/O (printf, scanf)
- Control structures
- Pointer operations
- Memory management concepts

## Running Examples

```bash
python3 example_usage.py
```

This will demonstrate the explainer with sample code in all three supported languages.

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)

## How It Works

1. **Language Detection**: Analyzes code patterns to identify the programming language
2. **Line Analysis**: Each line is parsed using regex patterns specific to the detected language
3. **Context Tracking**: Maintains state of variables, functions, and imports throughout analysis
4. **Explanation Generation**: Provides human-readable explanations for each code construct
5. **Summary**: Gives an overview of the code structure and components

Perfect for learning programming, code reviews, or understanding unfamiliar code!