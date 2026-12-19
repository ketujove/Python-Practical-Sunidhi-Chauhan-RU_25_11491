# Multi-Account Banking Application

class BankAccount:

    total_accounts = 0
    interest_rate = 5.0

    def __init__(self, account_no, name, balance=0):
        self.account_no = account_no
        self.name = name
        self.__balance = balance
        self._account_number = account_no
        self.transaction_history = []

        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(account_no):
        return account_no.isdigit() and len(account_no) == 10

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.transaction_history.append(f"Deposited: {amount}")
            print("Amount deposited successfully.")
        else:
            print("Invalid amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount.")
        elif amount <= self.__balance:
            self.__balance -= amount
            self.transaction_history.append(f"Withdrawn: {amount}")
            print("Withdrawal successful.")
        else:
            print("Insufficient balance.")

    def transfer(self, receiver, amount):
        if amount <= 0:
            print("Invalid amount.")
        elif amount <= self.__balance:
            self.__balance -= amount
            receiver.__balance += amount

            self.transaction_history.append(
                f"Transferred {amount} to {receiver.name}"
            )

            receiver.transaction_history.append(
                f"Received {amount} from {self.name}"
            )

            print("Transfer successful.")

        else:
            print("Insufficient balance.")

    def display_balance(self):
        print("Account Holder:", self.name)
        print("Account Number:", self.account_no)
        print("Balance:", self.__balance)

    def show_history(self):
        print("\nTransaction History:")
        for transaction in self.transaction_history:
            print(transaction)

    @classmethod
    def update_interest_rate(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate
            print("Interest rate updated.")
        else:
            print("Invalid interest rate.")


# Main Program

accounts = {}

while True:

    print("\n===== BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':

        account_no = input("Enter 10-digit account number: ")

        if not BankAccount.validate_account(account_no):
            print("Invalid account number.")
            continue

        if account_no in accounts:
            print("Account already exists.")
            continue

        name = input("Enter account holder name: ")
        balance = float(input("Enter opening balance: "))

        if balance < 0:
            print("Opening balance cannot be negative.")
            continue

        accounts[account_no] = BankAccount(
            account_no, name, balance
        )

        print("Account created successfully.")

    elif choice == '2':

        account_no = input("Enter account number: ")

        if account_no in accounts:
            amount = float(input("Enter deposit amount: "))
            accounts[account_no].deposit(amount)
        else:
            print("Account not found.")

    elif choice == '3':

        account_no = input("Enter account number: ")

        if account_no in accounts:
            amount = float(input("Enter withdrawal amount: "))
            accounts[account_no].withdraw(amount)
        else:
            print("Account not found.")

    elif choice == '4':

        sender = input("Enter sender account number: ")
        receiver = input("Enter receiver account number: ")

        if sender in accounts and receiver in accounts:
            amount = float(input("Enter transfer amount: "))
            accounts[sender].transfer(accounts[receiver], amount)
        else:
            print("Account not found.")

    elif choice == '5':

        account_no = input("Enter account number: ")

        if account_no in accounts:
            accounts[account_no].display_balance()
        else:
            print("Account not found.")

    elif choice == '6':

        account_no = input("Enter account number: ")

        if account_no in accounts:
            accounts[account_no].show_history()
        else:
            print("Account not found.")

    elif choice == '7':

        rate = float(input("Enter new interest rate: "))
        BankAccount.update_interest_rate(rate)

    elif choice == '8':

        print("Total Accounts:", BankAccount.total_accounts)

    elif choice == '9':
        print("Thank you for using our banking system.")
        break

    else:
        print("Invalid choice.")