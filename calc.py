# calc.py

import sys

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

if __name__ == "__main__":
    # The script will accept an operation type and two numbers from command-line arguments
    try:
        operation = sys.argv[1]
        num1 = float(sys.argv[2])
        num2 = float(sys.argv[3])
    except IndexError:
        print("Usage: python calc.py <add|sub|mul> <number1> <number2>")
        sys.exit(1)
    except ValueError:
        print("Error: Numbers must be valid.")
        sys.exit(1)
        
    result = None
    if operation == 'add':
        result = add(num1, num2)
    elif operation == 'sub':
        result = subtract(num1, num2)
    elif operation == 'mul':
        result = multiply(num1, num2)
    else:
        print(f"Error: Unknown operation '{operation}'")
        sys.exit(1)
    
    # Print the result so the workflow can capture it
    print(f"Result of {operation}: {result}")