# Name: Arth Kumar Das
# Roll Number: RU-25-11807
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

total_operations = 0  # global scope tracker


def track():
    """Demonstrates global scope: increments total operations executed."""
    global total_operations
    total_operations += 1


# ---------- (a) Recursive functions ----------
def fibonacci(n):
    track()
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    track()
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    track()
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
    track()
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


# ---------- (b) Arguments & scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_msg = f"{greeting}, {name}{punctuation}"   # local scope variable
    return local_msg


def scope_demo():
    track()
    x = "local x"
    print("  Inside function:", x)
    print("  Global total_operations so far:", total_operations)


# ---------- (c) Lambda / map / filter pipeline ----------
def pipeline(data):
    cleaned = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    squared = list(map(lambda x: x ** 2, cleaned))
    discounted = list(map(lambda x: round(x * 0.9, 2), cleaned))
    print("  Original          :", data)
    print("  Negatives removed :", cleaned)
    print("  Evens extracted   :", evens)
    print("  Squared values    :", squared)
    print("  10% discounted    :", discounted)


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("  Enter a valid integer.")


def get_list():
    while True:
        try:
            return [int(v) for v in input("Enter numbers separated by spaces: ").split()]
        except ValueError:
            print("  Only integers please.")


def main():
    while True:
        print("\n===== Functional & Recursive Toolkit =====")
        print("1. Recursion (Fibonacci / Factorial / List sum / Binary search)")
        print("2. Arguments & scope demo")
        print("3. Lambda / filter / map pipeline")
        print("0. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            n = get_int("Enter n (0-25): ")
            print("  Fibonacci sequence:", [fibonacci(i) for i in range(n + 1)])
            print(f"  Factorial({n}) =", factorial(n))
            lst = get_list()
            print("  Recursive sum =", list_sum(lst))
            srt = sorted(lst)
            t = get_int("Search target: ")
            print(f"  Binary search in {srt}: index = {binary_search(srt, t)}")
        elif ch == "2":
            print(" ", greet("Arth"))
            print(" ", greet("Arth", "Welcome"))
            print(" ", greet(name="Arth", punctuation="."))
            print(" ", greet(punctuation="?", greeting="Hi", name="Arth"))
            scope_demo()
        elif ch == "3":
            pipeline(get_list())
        elif ch == "0":
            break
        else:
            print("  Invalid choice.")
        print(f"[Total operations executed so far: {total_operations}]")


if __name__ == "__main__":
    main()
