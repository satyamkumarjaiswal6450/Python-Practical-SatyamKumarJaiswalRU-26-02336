# Name: Satyam Kumar Jaiswal
# Roll Number: RU-26-02336
# Unit: 2 | Question: 2.3
# Topic: Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate(choice, a, b=None):
    if choice == "1":
        return a + b, f"{a} + {b}"
    if choice == "2":
        return a - b, f"{a} - {b}"
    if choice == "3":
        return a * b, f"{a} * {b}"
    if choice == "4":
        return a / b, f"{a} / {b}"
    if choice == "5":
        return a ** b, f"{a} ** {b}"
    if choice == "6":
        if a < 0:
            raise NegativeSqrtError("Cannot find square root of a negative number.")
        return math.sqrt(a), f"sqrt({a})"
    if choice == "7":
        return math.log(a), f"log({a})"
    if choice == "8":
        return math.sin(math.radians(a)), f"sin({a} degrees)"
    if choice == "9":
        return math.cos(math.radians(a)), f"cos({a} degrees)"
    raise ValueError("Invalid menu choice.")

def main():
    while True:
        print("\n===== SCIENTIFIC CALCULATOR =====")
        print("1.Add 2.Subtract 3.Multiply 4.Divide 5.Power")
        print("6.Square root 7.Natural log 8.Sin 9.Cos 10.History 0.Exit")
        choice = input("Enter choice: ")
        if choice == "0":
            break
        if choice == "10":
            print("Valid calculation history:", history)
            continue

        try:
            a = float(input("Enter first value / angle: "))
            b = None
            if choice in ("1", "2", "3", "4", "5"):
                b = float(input("Enter second value: "))
            result, expression = calculate(choice, a, b)
            if not math.isfinite(result):
                raise OverflowError("Result is too large or not finite.")
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")
        except NegativeSqrtError as error:
            print("Custom exception:", error)
        except ValueError as error:
            print("Value error:", error)
        except OverflowError as error:
            print("Overflow error:", error)
        else:
            print("Result:", result)
            history.append({"expression": expression, "result": result})
            print("Calculation completed successfully.")
        finally:
            print("Audit: calculator operation checked.")

if __name__ == "__main__":
    main()
