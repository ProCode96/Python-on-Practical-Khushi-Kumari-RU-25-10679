# Name: Khushi Kumari
# Roll Number: RU-25-10679
# Unit: 2
# Question Number: 2.3
# Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    """Raised when a negative number is passed to square root."""

def calculate(operation, a, b=None):
    if operation == "add":
        return a + b
    if operation == "subtract":
        return a - b
    if operation == "multiply":
        return a * b
    if operation == "divide":
        return a / b
    if operation == "power":
        return a ** b
    if operation == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Square root of a negative number is not real.")
        return math.sqrt(a)
    if operation == "log":
        return math.log(a)
    if operation == "sin":
        return math.sin(math.radians(a))
    if operation == "cos":
        return math.cos(math.radians(a))
    if operation == "tan":
        return math.tan(math.radians(a))
    raise ValueError("Unknown operation.")

def main():
    history = []
    menu = ("add", "subtract", "multiply", "divide", "power",
            "sqrt", "log", "sin", "cos", "tan")
    print("Scientific Calculator")
    print("Operations:", ", ".join(menu))
    while True:
        operation = input("\nOperation (or 'history'/'quit'): ").strip().lower()
        if operation == "quit":
            break
        if operation == "history":
            print("Valid calculation history:", history)
            continue

        try:
            if operation not in menu:
                raise ValueError("Please select an operation from the menu.")
            a = float(input("Enter first number: "))
            b = None
            if operation in ("add", "subtract", "multiply", "divide", "power"):
                b = float(input("Enter second number: "))
            result = calculate(operation, a, b)
        except ValueError as error:
            print("Input error:", error)
        except ZeroDivisionError:
            print("Math error: division by zero is not allowed.")
        except OverflowError:
            print("Math error: result is too large.")
        except NegativeSqrtError as error:
            print("Math error:", error)
        except (ValueError, TypeError) as error:
            print("Calculation error:", error)
        else:
            print("Result:", result)
            history.append((operation, a, b, result))
        finally:
            print("Audit status: calculation attempt completed.")

    print("\nFinal valid calculation history:")
    for item in history:
        print(item)

if __name__ == "__main__":
    main()
