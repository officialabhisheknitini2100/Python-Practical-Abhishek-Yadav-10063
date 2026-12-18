# Name: Abhishek Yadav
# Roll Number: 10063
# Unit: 2
# Question Number: 2.3
# Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate(choice, value, second=None):
    if choice == "add":
        return value + second
    if choice == "subtract":
        return value - second
    if choice == "multiply":
        return value * second
    if choice == "divide":
        return value / second
    if choice == "power":
        return value ** second
    if choice == "sqrt":
        if value < 0:
            raise NegativeSqrtError("Square root of a negative number is not real.")
        return math.sqrt(value)
    if choice == "log":
        if value <= 0:
            raise ValueError("Logarithm requires a number greater than zero.")
        return math.log(value)
    if choice == "sin":
        return math.sin(math.radians(value))
    if choice == "cos":
        return math.cos(math.radians(value))
    if choice == "tan":
        if math.isclose(math.cos(math.radians(value)), 0.0, abs_tol=1e-12):
            raise ValueError("Tangent is undefined for this angle.")
        return math.tan(math.radians(value))
    raise ValueError("Unknown operation.")

def main():
    operations = {
        "1": ("add", 2), "2": ("subtract", 2), "3": ("multiply", 2),
        "4": ("divide", 2), "5": ("power", 2), "6": ("sqrt", 1),
        "7": ("log", 1), "8": ("sin", 1), "9": ("cos", 1), "10": ("tan", 1)
    }
    while True:
        print("\n1.Add 2.Subtract 3.Multiply 4.Divide 5.Power")
        print("6.Square root 7.Log 8.Sin 9.Cos 10.Tan 0.Exit")
        choice = input("Choose operation: ").strip()
        if choice == "0":
            break
        if choice not in operations:
            print("Invalid menu choice.")
            continue

        operation, count = operations[choice]
        try:
            first = float(input("Enter number: "))
            second = float(input("Enter second number: ")) if count == 2 else None
            result = calculate(operation, first, second)
        except NegativeSqrtError as error:
            print("Custom error:", error)
        except ValueError as error:
            print("Value error:", error)
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")
        except OverflowError:
            print("Error: Result is too large.")
        else:
            print("Result:", result)
            history.append({"operation": operation, "input": (first, second), "result": result})
        finally:
            print("Audit status: operation attempt recorded.")

    print("\nVALID CALCULATION HISTORY")
    for item in history:
        print(item)
    print("Valid calculations:", len(history))

if __name__ == "__main__":
    main()
