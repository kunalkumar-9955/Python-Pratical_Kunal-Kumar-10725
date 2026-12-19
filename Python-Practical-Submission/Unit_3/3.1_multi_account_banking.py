# Name: Kunal Kumar | Roll No: RU-25-10725 | Unit: 3 | Question: 3.1
"""Bank account application demonstrating encapsulation and class methods."""

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_no, owner, opening_balance=0):
        if not self.validate_account_number(account_no):
            raise ValueError("Account number must contain 8-12 digits.")
        if opening_balance < 0: raise ValueError("Opening balance cannot be negative.")
        self._account_no = account_no
        self.owner = owner
        self.__balance = float(opening_balance)
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return str(number).isdigit() and 8 <= len(str(number)) <= 12

    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0: raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    def deposit(self, amount):
        if amount <= 0: raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self.history.append(f"Deposited Rs.{amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0: raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance: raise ValueError("Overdraft prevented: insufficient balance.")
        self.__balance -= amount
        self.history.append(f"Withdrew Rs.{amount:.2f}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history.append(f"Transferred Rs.{amount:.2f} to {other._account_no}")

    def get_balance(self):
        return self.__balance

def main():
    accounts = {}
    while True:
        print("\n1 Create  2 Deposit  3 Withdraw  4 Transfer  5 Balance/history  6 Interest rate  0 Exit")
        choice = input("Choice: ")
        try:
            if choice == "0": break
            if choice == "1":
                no = input("8-12 digit account number: ")
                if no in accounts: raise ValueError("Account already exists.")
                name = input("Owner name: ")
                opening = float(input("Opening balance: "))
                accounts[no] = BankAccount(no, name, opening)
                print("Account created.")
            elif choice in {"2","3","4","5"}:
                no = input("Account number: ")
                if no not in accounts: raise ValueError("Account not found.")
                acc = accounts[no]
                if choice == "2": acc.deposit(float(input("Amount: ")))
                elif choice == "3": acc.withdraw(float(input("Amount: ")))
                elif choice == "4":
                    target = input("Receiver account: ")
                    if target not in accounts: raise ValueError("Receiver not found.")
                    acc.transfer(accounts[target], float(input("Amount: ")))
                else: print("Owner:", acc.owner, "| Balance:", acc.get_balance(), "| History:", acc.history)
            elif choice == "6":
                BankAccount.update_interest_rate(float(input("New annual rate (e.g. 0.05): ")))
                print("Updated rate:", BankAccount.interest_rate)
            else: print("Invalid option.")
        except ValueError as exc: print("Error:", exc)
    print("Total accounts created:", BankAccount.total_accounts)

if __name__ == "__main__":
    main()
