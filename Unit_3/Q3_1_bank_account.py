# Name: Abhishek Yadav
# Roll Number: 10063
# Unit: 3
# Question Number: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, owner, opening_balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6-12 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number  # protected convention
        self.owner = owner
        self.__balance = float(opening_balance)  # private balance
        self.transaction_history = [f"Account opened with Rs.{opening_balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return str(number).isdigit() and 6 <= len(str(number)) <= 12

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self.transaction_history.append(f"Deposited Rs.{amount:.2f}")
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds: overdraft is not allowed.")
        self.__balance -= amount
        self.transaction_history.append(f"Withdrew Rs.{amount:.2f}")
        return self.__balance

    def transfer(self, other_account, amount):
        self.withdraw(amount)
        other_account.deposit(amount)
        self.transaction_history.append(f"Transferred Rs.{amount:.2f} to {other_account._account_number}")
        other_account.transaction_history.append(f"Received Rs.{amount:.2f} from {self._account_number}")

    def get_balance(self):
        return self.__balance

    def show_history(self):
        print(f"\nTransaction history for {self.owner}:")
        for entry in self.transaction_history:
            print("-", entry)

def main():
    accounts = {}
    while True:
        print("\n1.Create account 2.Deposit 3.Withdraw 4.Transfer")
        print("5.Check balance 6.Update interest rate 7.Show history 0.Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "0":
                break
            elif choice == "1":
                number = input("6-12 digit account number: ").strip()
                if number in accounts:
                    raise ValueError("Account already exists.")
                owner = input("Account holder name: ")
                balance = float(input("Opening balance: "))
                accounts[number] = BankAccount(number, owner, balance)
                print("Account created.")
            elif choice in {"2", "3", "5", "7"}:
                number = input("Account number: ").strip()
                if number not in accounts:
                    raise ValueError("Account not found.")
                account = accounts[number]
                if choice == "2":
                    print("New balance:", account.deposit(float(input("Deposit amount: "))))
                elif choice == "3":
                    print("New balance:", account.withdraw(float(input("Withdrawal amount: "))))
                elif choice == "5":
                    print(f"Balance: Rs.{account.get_balance():.2f}")
                else:
                    account.show_history()
            elif choice == "4":
                source = input("From account: ").strip()
                destination = input("To account: ").strip()
                if source not in accounts or destination not in accounts:
                    raise ValueError("Both accounts must exist.")
                if source == destination:
                    raise ValueError("Choose two different accounts.")
                accounts[source].transfer(accounts[destination], float(input("Amount: ")))
                print("Transfer successful.")
            elif choice == "6":
                rate = float(input("New annual interest rate (e.g. 0.05 for 5%): "))
                BankAccount.update_interest_rate(rate)
                print("Interest rate updated:", BankAccount.interest_rate)
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Error:", error)
    print("Total accounts created:", BankAccount.total_accounts)

if __name__ == "__main__":
    main()
