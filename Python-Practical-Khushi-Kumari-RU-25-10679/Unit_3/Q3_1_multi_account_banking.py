# Name: Khushi Kumari
# Roll Number: RU-25-10679
# Unit: 3
# Question Number: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, owner, opening_balance=0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6-12 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number  # protected attribute
        self.owner = owner
        self.__balance = float(opening_balance)  # private balance
        self.transaction_history = []
        BankAccount.total_accounts += 1
        self.transaction_history.append(f"Account opened with {self.__balance:.2f}")

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.transaction_history.append(f"Deposited {amount:.2f}")
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.__balance:
            print("Transaction declined: insufficient balance (overdraft protection).")
        else:
            self.__balance -= amount
            self.transaction_history.append(f"Withdrew {amount:.2f}")
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Transfer declined: invalid amount or insufficient balance.")
            return
        self.__balance -= amount
        other.__balance += amount
        self.transaction_history.append(f"Transferred {amount:.2f} to {other._account_number}")
        other.transaction_history.append(f"Received {amount:.2f} from {self._account_number}")
        print("Transfer successful.")

    def get_balance(self):
        return self.__balance

    def display(self):
        print(f"Account: {self._account_number} | Owner: {self.owner} | Balance: {self.__balance:.2f}")

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

def main():
    accounts = {}
    while True:
        print("\nBANK MENU")
        print("1. Create account  2. Deposit  3. Withdraw")
        print("4. Transfer  5. Display accounts  6. Update interest rate")
        print("7. Show transaction history  0. Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                number = input("New 6-12 digit account number: ")
                if number in accounts:
                    print("Account already exists.")
                    continue
                owner = input("Account holder name: ")
                balance = float(input("Opening balance: "))
                accounts[number] = BankAccount(number, owner, balance)
                print("Account created.")
            elif choice in ("2", "3"):
                number = input("Account number: ")
                account = accounts.get(number)
                if not account:
                    print("Account not found.")
                    continue
                amount = float(input("Amount: "))
                account.deposit(amount) if choice == "2" else account.withdraw(amount)
            elif choice == "4":
                source = accounts.get(input("From account: "))
                target = accounts.get(input("To account: "))
                if source and target:
                    source.transfer(target, float(input("Amount: ")))
                else:
                    print("Both accounts must exist.")
            elif choice == "5":
                for account in accounts.values():
                    account.display()
                print("Total accounts:", BankAccount.total_accounts)
                print("Bank interest rate:", BankAccount.interest_rate * 100, "%")
            elif choice == "6":
                rate = float(input("New annual interest rate (e.g. 0.05): "))
                BankAccount.update_interest_rate(rate)
                print("Interest rate updated.")
            elif choice == "7":
                number = input("Account number: ")
                if number in accounts:
                    print(*accounts[number].transaction_history, sep="\n")
                else:
                    print("Account not found.")
            elif choice == "0":
                break
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Invalid input:", error)

if __name__ == "__main__":
    main()
