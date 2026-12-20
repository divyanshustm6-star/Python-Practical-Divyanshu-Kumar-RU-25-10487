"""
Name: Divyanshu Kumar
Roll Number: RU-25-10487
Unit: 2
Question Number: 2.3 - Fault-Tolerant Scientific Calculator & Logger
"""

import math


class NegativeSqrtError(Exception):
    """Raised when attempting square root of a negative number."""
    pass


def main() -> None:
    history = []
    print("=== FAULT-TOLERANT SCIENTIFIC CALCULATOR ===")
    print("Operations: add, sub, mul, div, pow, sqrt, log, sin, cos, history, exit")

    while True:
        op = input("\nOperation: ").strip().lower()
        if op == "exit":
            break
        if op == "history":
            print("\n--- Calculation History ---")
            for idx, record in enumerate(history, 1):
                print(f"{idx}. {record}")
            continue

        status = "FAILED"
        try:
            if op in {"add", "sub", "mul", "div", "pow"}:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                if op == "add":
                    res = a + b
                elif op == "sub":
                    res = a - b
                elif op == "mul":
                    res = a * b
                elif op == "div":
                    res = a / b
                else:
                    res = math.pow(a, b)
                expr = f"{op}({a}, {b}) = {res:.6g}"
            elif op in {"sqrt", "log", "sin", "cos"}:
                x = float(input("Enter value: "))
                if op == "sqrt":
                    if x < 0:
                        raise NegativeSqrtError("Cannot take square root of a negative number.")
                    res = math.sqrt(x)
                elif op == "log":
                    res = math.log10(x)
                elif op == "sin":
                    res = math.sin(math.radians(x))
                else:
                    res = math.cos(math.radians(x))
                expr = f"{op}({x}) = {res:.6g}"
            else:
                print("Unknown operation.")
                continue
        except ValueError as e:
            print(f"ValueError: {e}")
        except ZeroDivisionError:
            print("ZeroDivisionError: Division by zero is not allowed.")
        except OverflowError:
            print("OverflowError: Numeric result too large.")
        except NegativeSqrtError as e:
            print(f"NegativeSqrtError: {e}")
        else:
            status = "SUCCESS"
            history.append(expr)
            print(f"Result: {expr}")
        finally:
            print(f"[AUDIT] Operation '{op}' completed with status: {status}")


if __name__ == "__main__":
    main()
