from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


def analyze_known_error(language, error_message):
    error = error_message.lower()

    # ---------------- JAVA ----------------
    if language == "java":
        if "nullpointerexception" in error:
            return {
                "error_found": "NullPointerException",
                "error_category": "Runtime Error",
                "meaning": "You are trying to use an object that has not been initialized and is currently null.",
                "possible_cause": "A variable was declared but no object was assigned before using it.",
                "suggested_fix": "Initialize the object before accessing its methods or properties, and add null checks where needed.",
                "learning_tip": "In Java, object variables store references. If no object is assigned, the reference remains null.",
                "sample_corrected_code": """String name = "DebugMate";
System.out.println(name.length());""",
                "error_severity": "High",
                "confidence_score": "98%"
            }

        elif "arrayindexoutofboundsexception" in error or "indexoutofboundsexception" in error:
            return {
                "error_found": "ArrayIndexOutOfBoundsException",
                "error_category": "Runtime Error",
                "meaning": "You are trying to access an array index that does not exist.",
                "possible_cause": "The index is less than 0 or greater than/equal to array length.",
                "suggested_fix": "Check array length before accessing elements and make sure loops use correct boundaries.",
                "learning_tip": "Java arrays start at index 0 and end at length - 1.",
                "sample_corrected_code": """int[] arr = {10, 20, 30};
System.out.println(arr[2]); // valid""",
                "error_severity": "High",
                "confidence_score": "97%"
            }

        elif "arithmeticexception" in error or "/ by zero" in error:
            return {
                "error_found": "ArithmeticException",
                "error_category": "Runtime Error",
                "meaning": "A mathematical operation failed, commonly division by zero.",
                "possible_cause": "The denominator became zero during division.",
                "suggested_fix": "Check that the divisor is not zero before performing division.",
                "learning_tip": "Always validate input values before doing arithmetic operations.",
                "sample_corrected_code": """int a = 10, b = 2;
if (b != 0) {
    System.out.println(a / b);
}""",
                "error_severity": "Medium",
                "confidence_score": "96%"
            }

        elif "cannot find symbol" in error:
            return {
                "error_found": "Cannot Find Symbol",
                "error_category": "Compilation Error",
                "meaning": "Java cannot recognize a variable, method, or class name.",
                "possible_cause": "Misspelled variable name, undeclared variable, or wrong method/class name.",
                "suggested_fix": "Check spelling carefully and ensure the variable/method/class is declared before use.",
                "learning_tip": "Java is case-sensitive, so 'Name' and 'name' are different.",
                "sample_corrected_code": """int number = 10;
System.out.println(number);""",
                "error_severity": "Medium",
                "confidence_score": "95%"
            }

        elif "incompatible types" in error:
            return {
                "error_found": "Incompatible Types",
                "error_category": "Compilation Error",
                "meaning": "You are assigning a value of one data type to another incompatible data type.",
                "possible_cause": "For example, assigning a String to an int variable.",
                "suggested_fix": "Use matching data types or perform proper type conversion.",
                "learning_tip": "Always match the variable type with the value being assigned.",
                "sample_corrected_code": """int age = 20;
String name = "Chinnu";""",
                "error_severity": "Medium",
                "confidence_score": "94%"
            }

        elif "numberformatexception" in error:
            return {
                "error_found": "NumberFormatException",
                "error_category": "Runtime Error",
                "meaning": "Java failed to convert a String into a number.",
                "possible_cause": "The String contains letters, spaces, or invalid numeric format.",
                "suggested_fix": "Make sure the input contains only valid numeric characters before parsing.",
                "learning_tip": "Use try-catch when converting user input into numbers.",
                "sample_corrected_code": """String s = "123";
int num = Integer.parseInt(s);
System.out.println(num);""",
                "error_severity": "Medium",
                "confidence_score": "95%"
            }

        elif "inputmismatchexception" in error:
            return {
                "error_found": "InputMismatchException",
                "error_category": "Runtime Error",
                "meaning": "The input type entered does not match what Scanner expected.",
                "possible_cause": "For example, entering text when nextInt() expects a number.",
                "suggested_fix": "Enter the correct input type or validate input before reading.",
                "learning_tip": "Scanner methods like nextInt() and nextDouble() expect matching data types.",
                "sample_corrected_code": """Scanner sc = new Scanner(System.in);
int age = sc.nextInt();""",
                "error_severity": "Medium",
                "confidence_score": "94%"
            }

        elif "stringindexoutofboundsexception" in error:
            return {
                "error_found": "StringIndexOutOfBoundsException",
                "error_category": "Runtime Error",
                "meaning": "You tried to access a character index that does not exist in the string.",
                "possible_cause": "The index is negative or greater than/equal to string length.",
                "suggested_fix": "Check string length before using charAt() or substring().",
                "learning_tip": "String indices also start at 0 and end at length - 1.",
                "sample_corrected_code": """String text = "Java";
System.out.println(text.charAt(2));""",
                "error_severity": "High",
                "confidence_score": "95%"
            }

        elif "classnotfoundexception" in error:
            return {
                "error_found": "ClassNotFoundException",
                "error_category": "Runtime Error",
                "meaning": "Java could not find the required class during execution.",
                "possible_cause": "Missing library, wrong classpath, or incorrect class name.",
                "suggested_fix": "Check imports, library setup, and classpath configuration.",
                "learning_tip": "This often happens when external libraries are not added properly.",
                "sample_corrected_code": """// Ensure required .jar files are added properly
import java.util.ArrayList;""",
                "error_severity": "High",
                "confidence_score": "90%"
            }

        elif "nosuchelementexception" in error:
            return {
                "error_found": "NoSuchElementException",
                "error_category": "Runtime Error",
                "meaning": "You tried to access an element that does not exist.",
                "possible_cause": "Calling next() on empty input or accessing iterator elements when none are left.",
                "suggested_fix": "Check if input or collection has elements before accessing.",
                "learning_tip": "Use hasNext() with Scanner or iterators before calling next().",
                "sample_corrected_code": """if (sc.hasNext()) {
    System.out.println(sc.next());
}""",
                "error_severity": "Medium",
                "confidence_score": "92%"
            }

        elif "stack overflow" in error or "stackoverflowerror" in error:
            return {
                "error_found": "StackOverflowError",
                "error_category": "Runtime Error",
                "meaning": "The program used too much call stack memory, often due to infinite recursion.",
                "possible_cause": "A recursive method keeps calling itself without a proper base condition.",
                "suggested_fix": "Add a valid base case in recursion and ensure recursion stops.",
                "learning_tip": "Every recursive function must have a stopping condition.",
                "sample_corrected_code": """void printNum(int n) {
    if (n == 0) return;
    System.out.println(n);
    printNum(n - 1);
}""",
                "error_severity": "High",
                "confidence_score": "96%"
            }

        elif "illegalargumentexception" in error:
            return {
                "error_found": "IllegalArgumentException",
                "error_category": "Runtime Error",
                "meaning": "A method received an invalid or inappropriate argument.",
                "possible_cause": "Passing a value outside the expected range or format.",
                "suggested_fix": "Validate arguments before passing them to methods.",
                "learning_tip": "Methods often expect inputs within specific limits or formats.",
                "sample_corrected_code": """int age = 18;
if (age >= 0) {
    System.out.println(age);
}""",
                "error_severity": "Medium",
                "confidence_score": "91%"
            }

    # ---------------- PYTHON ----------------
    elif language == "python":
        if "indentationerror" in error:
            return {
                "error_found": "IndentationError",
                "error_category": "Syntax Error",
                "meaning": "Python expected proper indentation but found incorrect spacing.",
                "possible_cause": "Missing spaces/tabs after statements like if, for, while, or function definitions.",
                "suggested_fix": "Use consistent indentation (usually 4 spaces) for all code blocks.",
                "learning_tip": "Indentation is part of Python syntax, not just formatting.",
                "sample_corrected_code": """if True:
    print("Hello")""",
                "error_severity": "High",
                "confidence_score": "98%"
            }

        elif "zerodivisionerror" in error:
            return {
                "error_found": "ZeroDivisionError",
                "error_category": "Runtime Error",
                "meaning": "You tried to divide a number by zero.",
                "possible_cause": "The denominator value is 0.",
                "suggested_fix": "Check if the denominator is zero before division.",
                "learning_tip": "Division by zero is not allowed in Python.",
                "sample_corrected_code": """a = 10
b = 2
if b != 0:
    print(a / b)""",
                "error_severity": "Medium",
                "confidence_score": "97%"
            }

        elif "nameerror" in error:
            return {
                "error_found": "NameError",
                "error_category": "Runtime Error",
                "meaning": "Python found a variable or function name that has not been defined.",
                "possible_cause": "Misspelled variable/function name or used before declaration.",
                "suggested_fix": "Make sure the variable or function is defined before using it.",
                "learning_tip": "Python reads code line by line, so order matters.",
                "sample_corrected_code": """name = "DebugMate"
print(name)""",
                "error_severity": "Medium",
                "confidence_score": "96%"
            }

        elif "typeerror" in error:
            return {
                "error_found": "TypeError",
                "error_category": "Runtime Error",
                "meaning": "An operation or function was used with an inappropriate data type.",
                "possible_cause": "Trying to add a string and integer directly, or passing wrong argument type.",
                "suggested_fix": "Convert data types properly before using them together.",
                "learning_tip": "Use type conversion like int(), str(), or float() when needed.",
                "sample_corrected_code": """age = 20
text = "Age: " + str(age)
print(text)""",
                "error_severity": "Medium",
                "confidence_score": "95%"
            }

        elif "syntaxerror" in error:
            return {
                "error_found": "SyntaxError",
                "error_category": "Syntax Error",
                "meaning": "Python found invalid code syntax.",
                "possible_cause": "Missing colon, bracket, quote, or incorrect statement structure.",
                "suggested_fix": "Carefully check the line for missing symbols or wrong syntax.",
                "learning_tip": "Syntax errors usually point to where Python got confused, not always where the real mistake started.",
                "sample_corrected_code": """for i in range(3):
    print(i)""",
                "error_severity": "High",
                "confidence_score": "94%"
            }

        elif "indexerror" in error:
            return {
                "error_found": "IndexError",
                "error_category": "Runtime Error",
                "meaning": "You tried to access a list or sequence index that does not exist.",
                "possible_cause": "The index is out of range for the list or tuple.",
                "suggested_fix": "Check the length before accessing and use valid indices only.",
                "learning_tip": "Python list indices start at 0 and end at len(list)-1.",
                "sample_corrected_code": """nums = [10, 20, 30]
print(nums[2])""",
                "error_severity": "High",
                "confidence_score": "96%"
            }

        elif "keyerror" in error:
            return {
                "error_found": "KeyError",
                "error_category": "Runtime Error",
                "meaning": "You tried to access a dictionary key that does not exist.",
                "possible_cause": "The key is missing or misspelled.",
                "suggested_fix": "Check if the key exists using 'in' or use dict.get().",
                "learning_tip": "Dictionaries use keys, not index positions.",
                "sample_corrected_code": """student = {"name": "Chinnu"}
print(student.get("name"))""",
                "error_severity": "Medium",
                "confidence_score": "95%"
            }

        elif "attributeerror" in error:
            return {
                "error_found": "AttributeError",
                "error_category": "Runtime Error",
                "meaning": "You tried to use a method or property that the object does not have.",
                "possible_cause": "Wrong method name or using a method on the wrong data type.",
                "suggested_fix": "Check the object type and confirm the method/property exists.",
                "learning_tip": "Different Python data types support different methods.",
                "sample_corrected_code": """text = "hello"
print(text.upper())""",
                "error_severity": "Medium",
                "confidence_score": "94%"
            }

        elif "valueerror" in error:
            return {
                "error_found": "ValueError",
                "error_category": "Runtime Error",
                "meaning": "A function received the correct type but an invalid value.",
                "possible_cause": "For example, converting non-numeric text to int.",
                "suggested_fix": "Validate the value before passing it to the function.",
                "learning_tip": "Type may be correct, but the content of the value can still be invalid.",
                "sample_corrected_code": """num = int("123")
print(num)""",
                "error_severity": "Medium",
                "confidence_score": "95%"
            }

        elif "modulenotfounderror" in error:
            return {
                "error_found": "ModuleNotFoundError",
                "error_category": "Import Error",
                "meaning": "Python could not find the module you are trying to import.",
                "possible_cause": "The package is not installed or the module name is wrong.",
                "suggested_fix": "Install the package using pip or correct the import name.",
                "learning_tip": "External libraries must be installed before importing them.",
                "sample_corrected_code": """# Example
# pip install flask
from flask import Flask""",
                "error_severity": "High",
                "confidence_score": "96%"
            }

        elif "filenotfounderror" in error:
            return {
                "error_found": "FileNotFoundError",
                "error_category": "Runtime Error",
                "meaning": "Python could not find the file you tried to open.",
                "possible_cause": "Wrong file path, wrong file name, or file does not exist.",
                "suggested_fix": "Check the file path and make sure the file exists in the correct location.",
                "learning_tip": "Relative paths depend on the folder where your program is running.",
                "sample_corrected_code": """with open("data.txt", "r") as file:
    print(file.read())""",
                "error_severity": "Medium",
                "confidence_score": "95%"
            }

        elif "recursionerror" in error:
            return {
                "error_found": "RecursionError",
                "error_category": "Runtime Error",
                "meaning": "A recursive function called itself too many times.",
                "possible_cause": "Missing or incorrect base condition in recursion.",
                "suggested_fix": "Add a valid base case so recursion stops correctly.",
                "learning_tip": "Every recursive function must have a stopping condition.",
                "sample_corrected_code": """def countdown(n):
    if n == 0:
        return
    print(n)
    countdown(n - 1)""",
                "error_severity": "High",
                "confidence_score": "96%"
            }

        elif "importerror" in error:
            return {
                "error_found": "ImportError",
                "error_category": "Import Error",
                "meaning": "Python failed to import a module or object.",
                "possible_cause": "Wrong module name, wrong object name, or missing package.",
                "suggested_fix": "Check the import statement carefully and verify the package is installed.",
                "learning_tip": "ImportError often happens when module structure or names are incorrect.",
                "sample_corrected_code": """from math import sqrt
print(sqrt(16))""",
                "error_severity": "Medium",
                "confidence_score": "92%"
            }

    # ---------------- C / C++ ----------------
    elif language == "cpp":
        if "segmentation fault" in error:
            return {
                "error_found": "Segmentation Fault",
                "error_category": "Runtime Error",
                "meaning": "The program tried to access invalid memory.",
                "possible_cause": "Accessing an invalid pointer, array out of bounds, or uninitialized memory.",
                "suggested_fix": "Check pointers, array indices, and make sure memory is valid before accessing it.",
                "learning_tip": "Memory errors are common in C/C++ because you control low-level access directly.",
                "sample_corrected_code": """int arr[3] = {1, 2, 3};
cout << arr[2];""",
                "error_severity": "High",
                "confidence_score": "97%"
            }

        elif "syntax error" in error:
            return {
                "error_found": "Syntax Error",
                "error_category": "Compilation Error",
                "meaning": "The compiler found invalid C/C++ syntax.",
                "possible_cause": "Missing semicolon, bracket, or incorrect statement structure.",
                "suggested_fix": "Check semicolons, braces, and statement formatting carefully.",
                "learning_tip": "In C/C++, even a missing semicolon can stop the whole program from compiling.",
                "sample_corrected_code": """#include <iostream>
using namespace std;

int main() {
    cout << "Hello";
    return 0;
}""",
                "error_severity": "High",
                "confidence_score": "95%"
            }

        elif "undeclared identifier" in error or "was not declared in this scope" in error:
            return {
                "error_found": "Undeclared Identifier",
                "error_category": "Compilation Error",
                "meaning": "A variable or function is being used before declaration.",
                "possible_cause": "Misspelled variable name or forgot to declare it.",
                "suggested_fix": "Declare the variable before using it and check spelling carefully.",
                "learning_tip": "C/C++ requires variables to be declared before use.",
                "sample_corrected_code": """int number = 10;
cout << number;""",
                "error_severity": "Medium",
                "confidence_score": "94%"
            }

        elif "expected ';'" in error or "expected ;" in error:
            return {
                "error_found": "Missing Semicolon",
                "error_category": "Compilation Error",
                "meaning": "The compiler expected a semicolon at the end of a statement.",
                "possible_cause": "A statement was written without ending it with ';'.",
                "suggested_fix": "Add a semicolon at the end of the statement.",
                "learning_tip": "Most C/C++ statements must end with a semicolon.",
                "sample_corrected_code": """int x = 10;
cout << x;""",
                "error_severity": "High",
                "confidence_score": "97%"
            }

        elif "out of range" in error:
            return {
                "error_found": "Out of Range Access",
                "error_category": "Runtime Error",
                "meaning": "The program tried to access an invalid position in an array, vector, or string.",
                "possible_cause": "Using an index larger than the size of the container.",
                "suggested_fix": "Check size before accessing elements and use valid indices only.",
                "learning_tip": "Always compare the index with container size before access.",
                "sample_corrected_code": """vector<int> v = {1, 2, 3};
cout << v[2];""",
                "error_severity": "High",
                "confidence_score": "92%"
            }

        elif "division by zero" in error or "floating point exception" in error:
            return {
                "error_found": "Division by Zero / Floating Point Exception",
                "error_category": "Runtime Error",
                "meaning": "A mathematical operation failed, usually because of division by zero.",
                "possible_cause": "The denominator became zero during execution.",
                "suggested_fix": "Check that the divisor is not zero before division.",
                "learning_tip": "Always validate numeric input before arithmetic operations.",
                "sample_corrected_code": """int a = 10, b = 2;
if (b != 0) {
    cout << a / b;
}""",
                "error_severity": "High",
                "confidence_score": "93%"
            }

        elif "invalid conversion" in error:
            return {
                "error_found": "Invalid Conversion",
                "error_category": "Compilation Error",
                "meaning": "The compiler found an incompatible type conversion.",
                "possible_cause": "Assigning one type to another without proper conversion.",
                "suggested_fix": "Use correct types or perform explicit type casting where appropriate.",
                "learning_tip": "C++ is strict about many type conversions.",
                "sample_corrected_code": """double x = 10.5;
int y = (int)x;""",
                "error_severity": "Medium",
                "confidence_score": "91%"
            }

        elif "no matching function for call" in error:
            return {
                "error_found": "No Matching Function for Call",
                "error_category": "Compilation Error",
                "meaning": "The compiler could not find a function that matches the given arguments.",
                "possible_cause": "Wrong number of arguments or wrong data types passed to a function.",
                "suggested_fix": "Check the function definition and pass the correct arguments.",
                "learning_tip": "Function calls must match the function signature exactly.",
                "sample_corrected_code": """void greet(string name) {
    cout << name;
}

greet("Chinnu");""",
                "error_severity": "Medium",
                "confidence_score": "93%"
            }

        elif "expected primary-expression" in error:
            return {
                "error_found": "Expected Primary Expression",
                "error_category": "Compilation Error",
                "meaning": "The compiler expected a valid value, variable, or expression but found invalid syntax.",
                "possible_cause": "Missing variable name, wrong operator placement, or incomplete expression.",
                "suggested_fix": "Check the line carefully for incomplete or incorrectly written expressions.",
                "learning_tip": "This error often happens because of a small syntax mistake near the shown line.",
                "sample_corrected_code": """int a = 5;
int b = 10;
cout << a + b;""",
                "error_severity": "High",
                "confidence_score": "90%"
            }

        elif "undefined reference" in error:
            return {
                "error_found": "Undefined Reference",
                "error_category": "Linker Error",
                "meaning": "The function or variable was declared, but its definition was not found during linking.",
                "possible_cause": "Declared a function but forgot to define it, or missing source file during compilation.",
                "suggested_fix": "Make sure every declared function is properly defined and all files are compiled together.",
                "learning_tip": "Compilation checks syntax, but linking connects definitions.",
                "sample_corrected_code": """void greet();

void greet() {
    cout << "Hello";
}""",
                "error_severity": "High",
                "confidence_score": "94%"
            }

        elif "stack overflow" in error:
            return {
                "error_found": "Stack Overflow",
                "error_category": "Runtime Error",
                "meaning": "The program used too much stack memory, often due to infinite recursion.",
                "possible_cause": "A recursive function keeps calling itself without a proper stopping condition.",
                "suggested_fix": "Add a valid base case in recursion and ensure recursion stops.",
                "learning_tip": "Recursive functions must always move toward a base case.",
                "sample_corrected_code": """void countDown(int n) {
    if (n == 0) return;
    cout << n << endl;
    countDown(n - 1);
}""",
                "error_severity": "High",
                "confidence_score": "95%"
            }

    # ---------------- DEFAULT ----------------
    return {
        "error_found": "Unknown / Custom Error",
        "error_category": "General Analysis",
        "meaning": "This error is not in the current built-in knowledge base, but it still appears to be a valid coding issue.",
        "possible_cause": "The error may be language-specific, framework-specific, or a custom compiler/runtime message.",
        "suggested_fix": "Read the exact error line carefully, check syntax, variable names, null values, indices, imports, file paths, and data types.",
        "learning_tip": "A good debugging habit is: read the error, identify the line, understand the cause, then test a small fix.",
        "sample_corrected_code": "No sample available for this custom error yet.",
        "error_severity": "Unknown",
        "confidence_score": "70%"
    }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()

    language = data.get("language", "").lower()
    error_message = data.get("error_message", "").strip()

    result = analyze_known_error(language, error_message)
    return jsonify(result)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=3000, debug=True)
