# Name: Satyam Kumar Jaiswal
# Roll Number: RU-26-02336
# Unit: 3 | Question: 3.1
# Topic: Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, owner, balance=0.0):
        self.__balance = balance
        self._account_number = account_number
        self.owner = owner
        self.transaction_history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and len(number) >= 4

    @classmethod
    def update_interest_rate(cls, new_rate):
        cls.interest_rate = new_rate

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
            return
        self.__balance += amount
        self.transaction_history.append(f"Deposit: Rs. {amount:.2f}")
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft is not allowed.")
        else:
            self.__balance -= amount
            self.transaction_history.append(f"Withdraw: Rs. {amount:.2f}")
            print("Withdrawal successful.")

    def transfer(self, receiver, amount):
        if amount <= 0 or amount > self.__balance:
            print("Transfer failed: invalid amount or insufficient balance.")
            return
        self.__balance -= amount
        receiver.__balance += amount
        self.transaction_history.append(
            f"Transferred Rs. {amount:.2f} to {receiver._account_number}")
        receiver.transaction_history.append(
            f"Received Rs. {amount:.2f} from {self._account_number}")
        print("Transfer successful.")

    def display(self):
        print("\nAccount:", self._account_number)
        print("Owner:", self.owner)
        print("Balance: Rs.", round(self.__balance, 2))
        print("Transaction history:")
        for item in self.transaction_history:
            print("-", item)

def main():
    accounts = {}
    while True:
        print("\n===== BANK MENU =====")
        print("1.Create account 2.Deposit 3.Withdraw 4.Transfer")
        print("5.Display account 6.Update interest rate 7.Total accounts 0.Exit")
        choice = input("Choice: ")
        if choice == "0":
            break
        elif choice == "1":
            number = input("Account number (minimum 4 digits): ")
            if not BankAccount.validate_account_number(number) or number in accounts:
                print("Invalid or duplicate account number.")
                continue
            owner = input("Account holder name: ")
            balance = float(input("Opening balance: Rs. "))
            if balance < 0:
                print("Opening balance cannot be negative.")
                continue
            accounts[number] = BankAccount(number, owner, balance)
            print("Account created.")
        elif choice in ("2", "3", "5"):
            number = input("Account number: ")
            if number not in accounts:
                print("Account not found.")
                continue
            if choice == "2":
                accounts[number].deposit(float(input("Deposit amount: ")))
            elif choice == "3":
                accounts[number].withdraw(float(input("Withdrawal amount: ")))
            else:
                accounts[number].display()
        elif choice == "4":
            sender = input("Sender account number: ")
            receiver = input("Receiver account number: ")
            if sender not in accounts or receiver not in accounts or sender == receiver:
                print("Check account numbers.")
            else:
                amount = float(input("Transfer amount: "))
                accounts[sender].transfer(accounts[receiver], amount)
        elif choice == "6":
            rate = float(input("New interest rate (e.g. 0.05 for 5%): "))
            if rate < 0:
                print("Rate cannot be negative.")
            else:
                BankAccount.update_interest_rate(rate)
                print("Interest rate updated.")
        elif choice == "7":
            print("Total accounts:", BankAccount.total_accounts)
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
