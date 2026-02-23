import argparse

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        print("Error: Cannot divide by zero.")
        return None
    return a / b

def main():
    parser = argparse.ArgumentParser(description="A simple command-line calculator.")
    parser.add_argument("num1", type=float, help="The first number")
    parser.add_argument("operator", type=str, choices=["+", "-", "*", "/"], help="The arithmetic operator")
    parser.add_argument("num2", type=float, help="The second number")
    
    args = parser.parse_args()
    
    result = None
    if args.operator == '+':
        result = add(args.num1, args.num2)
    elif args.operator == '-':
        result = subtract(args.num1, args.num2)
    elif args.operator == '*':
        result = multiply(args.num1, args.num2)
    elif args.operator == '/':
        result = divide(args.num1, args.num2)
        
    if result is not None:
        print(f"Result: {result}")

if __name__ == "__main__":
    main()
