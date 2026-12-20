# Name: Arth Kumar Das
# Roll Number: RU-25-11807
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []


def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b          # may raise ZeroDivisionError
def power(a, b): return math.pow(a, b)   # may raise OverflowError


def sqrt(a):
    if a < 0:
        raise NegativeSqrtError("Cannot take square root of a negative number.")
    return math.sqrt(a)


def log(a): return math.log10(a)     # ValueError if a <= 0
def sin(a): return math.sin(math.radians(a))
def cos(a): return math.cos(math.radians(a))
def tan(a): return math.tan(math.radians(a))


BINARY = {"+": add, "-": sub, "*": mul, "/": div, "^": power}
UNARY = {"sqrt": sqrt, "log": log, "sin": sin, "cos": cos, "tan": tan}


def calculate():
    op = input("Operation (+ - * / ^ sqrt log sin cos tan): ").strip().lower()
    expr = None
    try:
        if op in BINARY:
            a = float(input("First number: "))
            b = float(input("Second number: "))
            result = BINARY[op](a, b)
            expr = f"{a} {op} {b}"
        elif op in UNARY:
            a = float(input("Number (degrees for trig): "))
            result = UNARY[op](a)
            expr = f"{op}({a})"
        else:
            print("  Unknown operation.")
            return
    except ValueError as e:
        print(f"  ValueError: {e}")
    except ZeroDivisionError:
        print("  ZeroDivisionError: division by zero is not allowed.")
    except OverflowError:
        print("  OverflowError: result is too large.")
    except NegativeSqrtError as e:
        print(f"  NegativeSqrtError: {e}")
    else:
        print(f"  Result: {expr} = {result}")
        history.append({"expression": expr, "result": result})
    finally:
        print(f"  [Audit] valid calculations logged so far: {len(history)}")


def show_history():
    if not history:
        print("  No history yet.")
    for i, h in enumerate(history, 1):
        print(f"  {i}. {h['expression']} = {h['result']}")


def main():
    while True:
        print("\n===== Scientific Calculator =====")
        print("1. Calculate\n2. Show history\n0. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            calculate()
        elif ch == "2":
            show_history()
        elif ch == "0":
            print("Goodbye!")
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
