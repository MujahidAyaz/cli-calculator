"""
Simple command-line calculator with chained operations.
Supports +, -, *, / on a running total, with reset and quit options.
"""

def calculator():
    print("Chained Calculator (type 'q' to quit, 'r' to reset)")

    while True:
        start_input = input("\nEnter a starting number (or 'q' to quit): ")
        if start_input.lower() == 'q':
            print("Goodbye!")
            return

        try:
            result = float(start_input)
        except ValueError:
            print("Error: Please enter a valid number.")
            continue

        print(f"Current value: {result}")

        while True:
            op = input("Enter operator (+, -, *, /), 'r' to reset, or 'q' to quit: ")

            if op.lower() == 'q':
                print("Goodbye!")
                return
            if op.lower() == 'r':
                print("Resetting...")
                break

            if op not in ("+", "-", "*", "/"):
                print("Invalid operator")
                continue

            num_input = input("Enter next number: ")
            try:
                num = float(num_input)
            except ValueError:
                print("Error: Please enter a valid number.")
                continue

            try:
                if op == "+":
                    result += num
                elif op == "-":
                    result -= num
                elif op == "*":
                    result *= num
                elif op == "/":
                    result /= num
            except ZeroDivisionError:
                print("Error: Cannot divide by zero.")
                continue

            print(f"Current value: {result}")


if __name__ == "__main__":
    calculator()