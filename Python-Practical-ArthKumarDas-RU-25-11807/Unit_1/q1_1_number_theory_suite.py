# Name: Arth Kumar Das
# Roll Number: RU-25-11807
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite

import math


def read_int(prompt, minimum=1):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)          # explicit type casting str -> int
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if value < minimum:
            print(f"  Please enter a number >= {minimum}.")
            continue
        return value


def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def option_prime():
    n = read_int("Enter a number (>= 2): ", 2)
    print(f"  Prime factors of {n}: {prime_factors(n)}")
    print(f"  {n} is {'a prime' if is_prime(n) else 'not a prime'} number.")


def option_armstrong_palindrome():
    n = read_int("Enter a number: ", 0)
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    print(f"  {n} is {'an Armstrong' if total == n else 'not an Armstrong'} number.")
    print(f"  {n} is {'a Palindrome' if digits == digits[::-1] else 'not a Palindrome'}.")


def option_gcd_lcm():
    a = read_int("Enter first number: ")
    b = read_int("Enter second number: ")
    x, y = a, b
    while y:                      # Euclid's algorithm using % operator
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd
    print(f"  GCD({a}, {b}) = {gcd}")
    print(f"  LCM({a}, {b}) = {lcm}")


def option_pyramid():
    rows = read_int("Enter number of rows: ")
    for i in range(1, rows + 1):
        print("  " + " " * (rows - i) + " ".join(str(j) for j in range(1, i + 1)))


def option_future():
    pass  # placeholder for a future option


def main():
    while True:
        print("\n===== Number Theory & Pattern Suite =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid pattern")
        print("5. (Reserved for future use)")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            option_prime()
        elif choice == "2":
            option_armstrong_palindrome()
        elif choice == "3":
            option_gcd_lcm()
        elif choice == "4":
            option_pyramid()
        elif choice == "5":
            option_future()
            print("  This option is coming soon.")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("  Invalid choice, try again.")
            continue              # re-prompt on invalid choice


if __name__ == "__main__":
    main()
