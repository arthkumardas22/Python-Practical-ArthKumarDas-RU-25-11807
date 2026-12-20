# Name: Arth Kumar Das
# Roll Number: RU-25-11807
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.1 - Multi-Account Banking Application

import re


class BankAccount:
    total_accounts = 0
    interest_rate = 3.5  # percent per annum

    def __init__(self, account_number, holder, opening_balance=0.0, overdraft_limit=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be 'AC' followed by 6 digits (e.g. AC123456).")
        self._account_number = account_number      # protected
        self.holder = holder
        self.__balance = float(opening_balance)    # private
        self.overdraft_limit = overdraft_limit
        self.transactions = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ----- helpers -----
    def _log(self, kind, amount):
        self.transactions.append((kind, amount, round(self.__balance, 2)))

    @property
    def balance(self):
        return self.__balance

    @property
    def account_number(self):
        return self._account_number

    # ----- operations -----
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if self.__balance - amount < -self.overdraft_limit:   # overdraft protection
            raise ValueError("Insufficient funds: overdraft limit exceeded.")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.transactions[-1] = ("TRANSFER-OUT", amount, round(self.__balance, 2))
        other.transactions[-1] = ("TRANSFER-IN", amount, round(other.balance, 2))

    def statement(self):
        print(f"\nStatement for {self.holder} ({self._account_number})")
        for kind, amt, bal in self.transactions:
            print(f"  {kind:<13} {amt:>10.2f}   Balance: {bal:>10.2f}")

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(number):
        return bool(re.fullmatch(r"AC\d{6}", number))

    def __str__(self):
        return f"{self._account_number} | {self.holder:<12} | Balance: {self.__balance:.2f}"


accounts = {}


def find(prompt):
    num = input(prompt).strip().upper()
    if num not in accounts:
        raise KeyError(f"Account {num} not found.")
    return accounts[num]


def read_amount(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        raise ValueError("Please enter a valid number.")


def main():
    while True:
        print("\n===== Banking Application =====")
        print("1. Create account    2. Deposit    3. Withdraw")
        print("4. Transfer          5. Statement  6. List accounts")
        print("7. Change interest rate           0. Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                num = input("Account number (AC + 6 digits): ").strip().upper()
                name = input("Holder name: ").strip()
                bal = read_amount("Opening balance: ")
                accounts[num] = BankAccount(num, name, bal, overdraft_limit=500)
                print("  Account created.")
            elif ch == "2":
                find("Account number: ").deposit(read_amount("Amount: "))
                print("  Deposit successful.")
            elif ch == "3":
                find("Account number: ").withdraw(read_amount("Amount: "))
                print("  Withdrawal successful.")
            elif ch == "4":
                src = find("From account: ")
                dst = find("To account: ")
                src.transfer(dst, read_amount("Amount: "))
                print("  Transfer successful.")
            elif ch == "5":
                find("Account number: ").statement()
            elif ch == "6":
                for acc in accounts.values():
                    print(" ", acc)
                print(f"  Total accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
            elif ch == "7":
                BankAccount.set_interest_rate(read_amount("New rate (%): "))
                print("  Rate updated.")
            elif ch == "0":
                break
            else:
                print("  Invalid choice.")
        except (ValueError, KeyError) as e:
            print(f"  Error: {e}")


if __name__ == "__main__":
    main()
