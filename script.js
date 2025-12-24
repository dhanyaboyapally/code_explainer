class CodeExplainer {
    constructor() {
        this.language = null;
        this.variables = {};
        this.functions = {};
        this.includes = [];
        
        this.initializeEventListeners();
    }
    
    initializeEventListeners() {
        const explainBtn = document.getElementById('explain-btn');
        const clearBtn = document.getElementById('clear-btn');
        const codeInput = document.getElementById('code-input');
        
        explainBtn.addEventListener('click', () => this.explainCode());
        clearBtn.addEventListener('click', () => this.clearAll());
        
        // Allow Ctrl+Enter to explain code
        codeInput.addEventListener('keydown', (e) => {
            if (e.ctrlKey && e.key === 'Enter') {
                this.explainCode();
            }
        });
    }
    
    detectLanguage(code) {
        // Python patterns
        if (/^\s*def\s+\w+\s*\(/m.test(code) || 
            /^\s*import\s+\w+/m.test(code) || 
            /^\s*from\s+\w+\s+import/m.test(code) ||
            /^\s*print\s*\(/m.test(code)) {
            return 'python';
        }
        
        // C++ patterns
        if (/#include\s*<iostream>/.test(code) || 
            /std::/.test(code) || 
            /cout\s*<</.test(code) || 
            /cin\s*>>/.test(code)) {
            return 'cpp';
        }
        
        // C patterns
        if (/#include\s*<stdio\.h>/.test(code) || 
            /printf\s*\(/.test(code) || 
            /scanf\s*\(/.test(code)) {
            return 'c';
        }
        
        return 'python'; // Default
    }
    
    analyzeLine(line, lineNum) {
        const stripped = line.trim();
        if (!stripped || stripped.startsWith('//') || (stripped.startsWith('#') && this.language === 'python')) {
            return this.explainComment(stripped);
        }
        
        switch(this.language) {
            case 'python':
                return this.analyzePythonLine(stripped, lineNum);
            case 'cpp':
                return this.analyzeCppLine(stripped, lineNum);
            case 'c':
                return this.analyzeCLine(stripped, lineNum);
            default:
                return `${this.language} statement: ${stripped}`;
        }
    }
    
    explainComment(line) {
        if (!line) return "Empty line - used for code readability and organization";
        if (line.startsWith('//') || line.startsWith('#')) {
            return `Comment: This is documentation/explanation text ignored by compiler`;
        }
        return "Comment or documentation line";
    }
    
    analyzePythonLine(line, lineNum) {
        const explanations = [];
        
        // Import statements
        if (line.startsWith('import ') || line.startsWith('from ')) {
            const moduleMatch = line.match(/import\s+(\w+)/);
            if (moduleMatch) {
                this.includes.push(moduleMatch[1]);
                explanations.push(`Importing module '${moduleMatch[1]}' to use its functions and classes`);
            }
        }
        
        // Function definitions
        else if (line.startsWith('def ')) {
            const funcMatch = line.match(/def\s+(\w+)\s*\((.*?)\):/);
            if (funcMatch) {
                const [, funcName, params] = funcMatch;
                this.functions[funcName] = params;
                explanations.push(`Defining function '${funcName}' with parameters: ${params || 'none'}`);
            }
        }
        
        // Class definitions
        else if (line.startsWith('class ')) {
            const classMatch = line.match(/class\s+(\w+)/);
            if (classMatch) {
                explanations.push(`Defining class '${classMatch[1]}' - a blueprint for creating objects`);
            }
        }
        
        // Variable assignments
        else if (line.includes('=') && !line.startsWith('if') && !line.startsWith('elif')) {
            const varMatch = line.match(/(\w+)\s*=\s*(.+)/);
            if (varMatch) {
                const [, varName, value] = varMatch;
                this.variables[varName] = value;
                explanations.push(`Assigning value '${value}' to variable '${varName}'`);
            }
        }
        
        // Control structures
        else if (line.startsWith('if ')) {
            const condition = line.slice(3).replace(':', '');
            explanations.push(`Conditional statement: if ${condition} is true, execute following indented code`);
        }
        else if (line.startsWith('elif ')) {
            const condition = line.slice(5).replace(':', '');
            explanations.push(`Alternative condition: else if ${condition} is true`);
        }
        else if (line.startsWith('else:')) {
            explanations.push("Else clause: execute if all previous conditions were false");
        }
        else if (line.startsWith('for ')) {
            explanations.push(`For loop: ${line} - iterate through sequence/range`);
        }
        else if (line.startsWith('while ')) {
            const condition = line.slice(6).replace(':', '');
            explanations.push(`While loop: repeat following code while ${condition} is true`);
        }
        
        // Function calls
        else if (line.includes('(') && line.includes(')')) {
            const funcCall = line.match(/(\w+)\s*\(/);
            if (funcCall) {
                const funcName = funcCall[1];
                if (funcName === 'print') {
                    explanations.push("Print statement: display output to console/terminal");
                } else if (funcName === 'input') {
                    explanations.push("Input statement: get user input from keyboard");
                } else if (this.functions[funcName]) {
                    explanations.push(`Calling user-defined function '${funcName}'`);
                } else {
                    explanations.push(`Calling function '${funcName}' - executing predefined code`);
                }
            }
        }
        
        // Return statements
        else if (line.startsWith('return')) {
            explanations.push("Return statement: exit function and optionally send back a value");
        }
        
        return explanations.length > 0 ? explanations.join(' | ') : `Python statement: ${line}`;
    }
    
    analyzeCppLine(line, lineNum) {
        const explanations = [];
        
        // Preprocessor directives
        if (line.startsWith('#include')) {
            const headerMatch = line.match(/#include\s*[<"](.*?)[>"]/);
            if (headerMatch) {
                this.includes.push(headerMatch[1]);
                explanations.push(`Including header file '${headerMatch[1]}' for library functions`);
            }
        }
        else if (line.startsWith('#define')) {
            explanations.push("Preprocessor macro definition - creates a constant or code replacement");
        }
        
        // Namespace
        else if (line.startsWith('using namespace')) {
            const nsMatch = line.match(/using namespace\s+(\w+)/);
            if (nsMatch) {
                explanations.push(`Using namespace '${nsMatch[1]}' - allows direct use of its functions`);
            }
        }
        
        // Function definitions
        else if (/\w+\s+\w+\s*\([^)]*\)\s*{/.test(line)) {
            const funcMatch = line.match(/(\w+)\s+(\w+)\s*\(([^)]*)\)/);
            if (funcMatch) {
                const [, returnType, funcName, params] = funcMatch;
                this.functions[funcName] = params;
                explanations.push(`Function '${funcName}' returning '${returnType}' with parameters: ${params || 'none'}`);
            }
        }
        
        // Variable declarations
        else if (/^\s*(int|float|double|char|string|bool)\s+\w+/.test(line)) {
            const varMatch = line.match(/(int|float|double|char|string|bool)\s+(\w+)/);
            if (varMatch) {
                const [, dataType, varName] = varMatch;
                this.variables[varName] = dataType;
                explanations.push(`Declaring variable '${varName}' of type '${dataType}'`);
            }
        }
        
        // Input/Output
        else if (line.includes('cout')) {
            explanations.push("Output statement: printing data to console using cout");
        }
        else if (line.includes('cin')) {
            explanations.push("Input statement: reading data from user using cin");
        }
        
        // Control structures
        else if (line.startsWith('if')) {
            explanations.push("Conditional statement: execute code block if condition is true");
        }
        else if (line.startsWith('else')) {
            explanations.push("Else clause: execute if condition was false");
        }
        else if (line.startsWith('for')) {
            explanations.push("For loop: iterate with initialization, condition, and increment");
        }
        else if (line.startsWith('while')) {
            explanations.push("While loop: repeat code block while condition remains true");
        }
        
        // Braces and semicolons
        else if (line === '{') {
            explanations.push("Opening brace: starts a code block");
        }
        else if (line === '}') {
            explanations.push("Closing brace: ends a code block");
        }
        else if (line.endsWith(';')) {
            explanations.push("Statement with semicolon terminator");
        }
        
        return explanations.length > 0 ? explanations.join(' | ') : `C++ statement: ${line}`;
    }
    
    analyzeCLine(line, lineNum) {
        const explanations = [];
        
        // Preprocessor directives
        if (line.startsWith('#include')) {
            const headerMatch = line.match(/#include\s*[<"](.*?)[>"]/);
            if (headerMatch) {
                this.includes.push(headerMatch[1]);
                explanations.push(`Including header '${headerMatch[1]}' for standard library functions`);
            }
        }
        else if (line.startsWith('#define')) {
            explanations.push("Macro definition: creating a constant or code replacement");
        }
        
        // Function definitions
        else if (/\w+\s+\w+\s*\([^)]*\)\s*{/.test(line)) {
            const funcMatch = line.match(/(\w+)\s+(\w+)\s*\(([^)]*)\)/);
            if (funcMatch) {
                const [, returnType, funcName, params] = funcMatch;
                this.functions[funcName] = params;
                if (funcName === 'main') {
                    explanations.push("Main function: program entry point where execution begins");
                } else {
                    explanations.push(`Function '${funcName}' returning '${returnType}' with parameters: ${params || 'none'}`);
                }
            }
        }
        
        // Variable declarations
        else if (/^\s*(int|float|double|char)\s+\w+/.test(line)) {
            const varMatch = line.match(/(int|float|double|char)\s+(\w+)/);
            if (varMatch) {
                const [, dataType, varName] = varMatch;
                this.variables[varName] = dataType;
                explanations.push(`Declaring variable '${varName}' of type '${dataType}' (allocating memory)`);
            }
        }
        
        // Input/Output functions
        else if (line.includes('printf')) {
            explanations.push("Printf: formatted output function to display text/variables to console");
        }
        else if (line.includes('scanf')) {
            explanations.push("Scanf: formatted input function to read data from user");
        }
        
        // Control structures
        else if (line.startsWith('if')) {
            explanations.push("If statement: conditional execution based on boolean expression");
        }
        else if (line.startsWith('else')) {
            explanations.push("Else clause: alternative execution path when if condition is false");
        }
        else if (line.startsWith('for')) {
            explanations.push("For loop: controlled iteration with initialization, condition, and increment");
        }
        else if (line.startsWith('while')) {
            explanations.push("While loop: repeat code block as long as condition is true");
        }
        
        // Return statement
        else if (line.startsWith('return')) {
            explanations.push("Return statement: exit function and optionally return a value");
        }
        
        // Braces
        else if (line === '{') {
            explanations.push("Opening brace: beginning of code block/scope");
        }
        else if (line === '}') {
            explanations.push("Closing brace: end of code block/scope");
        }
        
        return explanations.length > 0 ? explanations.join(' | ') : `C statement: ${line}`;
    }
    
    explainCode() {
        const codeInput = document.getElementById('code-input');
        const languageSelect = document.getElementById('language-select');
        const output = document.getElementById('explanation-output');
        const detectedLanguage = document.getElementById('detected-language');
        
        const code = codeInput.value.trim();
        if (!code) {
            alert('Please enter some code to explain!');
            return;
        }
        
        // Reset state
        this.variables = {};
        this.functions = {};
        this.includes = [];
        
        // Determine language
        const selectedLang = languageSelect.value;
        this.language = selectedLang === 'auto' ? this.detectLanguage(code) : selectedLang;
        
        // Show loading
        output.innerHTML = '<div class="loading"><div class="spinner"></div><div class="loading-text">🔍 Analyzing code...</div></div>';
        detectedLanguage.textContent = this.language.toUpperCase();
        
        // Process code with slight delay for loading effect
        setTimeout(() => {
            const lines = code.split('\n');
            let html = '';
            
            lines.forEach((line, index) => {
                if (line.trim()) {
                    const explanation = this.analyzeLine(line, index + 1);
                    html += `
                        <div class="code-line">
                            <span class="line-number">Line ${index + 1}:</span>
                            <code class="line-code">${this.escapeHtml(line)}</code>
                            <div class="line-explanation">→ ${explanation}</div>
                        </div>
                    `;
                }
            });
            
            // Add summary
            html += this.generateSummary();
            
            output.innerHTML = html;
        }, 500);
    }
    
    generateSummary() {
        let summaryHtml = '<div class="summary"><h4>📊 code_summary</h4>';
        
        if (this.includes.length > 0) {
            summaryHtml += `<div class="summary-item"><strong>📚 libraries:</strong> ${this.includes.join(', ')}</div>`;
        }
        
        if (Object.keys(this.functions).length > 0) {
            summaryHtml += `<div class="summary-item"><strong>⚡ functions:</strong> ${Object.keys(this.functions).join(', ')}</div>`;
        }
        
        if (Object.keys(this.variables).length > 0) {
            summaryHtml += `<div class="summary-item"><strong>🔢 variables:</strong> ${Object.keys(this.variables).join(', ')}</div>`;
        }
        
        summaryHtml += '</div>';
        return summaryHtml;
    }
    
    clearAll() {
        document.getElementById('code-input').value = '';
        document.getElementById('explanation-output').innerHTML = `
            <div class="placeholder">
                <p>// Enter your code and hit ANALYZE to see detailed breakdown 🚀</p>
                <div class="features">
                    <h4>✨ features:</h4>
                    <ul>
                        <li>🤖 Auto language detection</li>
                        <li>📝 Line-by-line breakdown</li>
                        <li>🔍 Variable & function tracking</li>
                        <li>🎯 Control structure analysis</li>
                        <li>📚 Library/import detection</li>
                    </ul>
                </div>
            </div>
        `;
        document.getElementById('detected-language').textContent = '';
        document.getElementById('language-select').value = 'auto';
    }
    
    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
}

// Initialize the code explainer when page loads
document.addEventListener('DOMContentLoaded', () => {
    new CodeExplainer();
});