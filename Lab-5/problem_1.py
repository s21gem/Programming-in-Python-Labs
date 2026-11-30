# Lab 05 - Problem 1: BankAccount class
# Topics: Classes, Objects, Attributes, Methods, Constructor (__init__), Input Validation

from datetime import date


class BankAccount:
    def __init__(self, account_number, customer_name, balance=0.0, date_of_opening=None):
        if balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self.account_number = account_number
        self.customer_name = customer_name
        self.balance = float(balance)
        self.date_of_opening = date_of_opening or date.today().isoformat()

    def deposit(self, amount):
        """Add money to the account. Returns True if the deposit was accepted."""
        if not isinstance(amount, (int, float)) or amount <= 0:
            print(f"Deposit rejected: {amount!r} is not a valid amount (must be a positive number).")
            return False
        self.balance += amount
        print(f"Deposited {amount:.2f}. New balance: {self.balance:.2f}")
        return True

    def withdraw(self, amount):
        """Take money out of the account. Returns True if the withdrawal was accepted."""
        if not isinstance(amount, (int, float)) or amount <= 0:
            print(f"Withdrawal rejected: {amount!r} is not a valid amount (must be a positive number).")
            return False
        if amount > self.balance:
            print(f"Withdrawal rejected: {amount:.2f} exceeds the available balance of {self.balance:.2f}.")
            return False
        self.balance -= amount
        print(f"Withdrew {amount:.2f}. New balance: {self.balance:.2f}")
        return True

    def check_balance(self):
        """Return the current balance."""
        return self.balance

    def show_info(self):
        print(f"Account No : {self.account_number}")
        print(f"Customer   : {self.customer_name}")
        print(f"Opened on  : {self.date_of_opening}")
        print(f"Balance    : {self.balance:.2f}")


if __name__ == "__main__":
    account = BankAccount("AIUB-1001", "Musa Abdullah", 5000, "2026-10-01")
    print("=== Account Details ===")
    account.show_info()

    print("\n=== Valid Transactions ===")
    account.deposit(1500)
    account.withdraw(2000)
    print("Current balance:", f"{account.check_balance():.2f}")

    print("\n=== Invalid Transactions ===")
    account.deposit(-500)          # negative amount
    account.deposit(0)             # zero amount
    account.deposit("abc")         # not a number
    account.withdraw(10000)        # more than the balance
    account.withdraw(-100)         # negative amount

    print("\n=== Final Account State ===")
    account.show_info()

    print("\n=== Invalid Opening Balance ===")
    try:
        BankAccount("AIUB-1002", "Test User", -100)
    except ValueError as error:
        print("Account not created:", error)
