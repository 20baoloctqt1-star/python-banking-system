accounts = {}


class Account:

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"${amount} deposited.")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds.")
        else:
            self.balance -= amount
            print(f"${amount} withdrawn.")

    def show_balance(self):
        print(f"{self.name}'s balance: ${self.balance}")


class SavingAccount(Account):

    def __init__(self, name, balance, interest_rate):
        super().__init__(name, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate / 100
        self.balance += interest
        print(f"Interest added: ${interest:.2f}")


class LoanAccount(Account):

    def __init__(self, name, balance, loan_balance):
        super().__init__(name, balance)
        self.loan_balance = loan_balance

    def show_loan(self):
        print(f"Remaining loan: ${self.loan_balance}")

    def make_payment(self, amount):
        if amount > self.loan_balance:
            amount = self.loan_balance

        self.loan_balance -= amount
        print(f"Paid ${amount} toward the loan.")


def create_account():
    print("-> Creating a account...")

    name = input("Name: ").strip()

    while True:
        account_type = input(
            "1. Saving Account\n"
            "2. Loan Account\n"
            "Choose: "
        )
        if account_type == "1":

            balance = float(input("Balance: "))
            interest_rate = float(input("Interest Rate: "))

            accounts[name.lower()] = SavingAccount(
                name,
                balance,
                interest_rate
            )
            print(f"{name}'s account created successfully.")
            break

        elif account_type == "2":

            balance = float(input("Balance: "))
            loan_balance = float(input("Loan Balance: "))

            accounts[name.lower()] = LoanAccount(
                name,
                balance,
                loan_balance
            )
            print(f"{name}'s account created successfully.")
            break
        else:
            print("Please enter a valid value")


def deposit_money():

    name = input("Account holder name: ").strip()

    if name not in accounts:
        print("Account not found.")
        return

    amount = float(input("Amount to deposit: "))

    accounts[name].deposit(amount)


def withdraw_money():

    name = input("Account holder name: ")

    if name not in accounts:
        print("Account not found.")
        return

    amount = float(input("Amount to withdraw: "))

    accounts[name].withdraw(amount)


def show_balance():

    name = input("Account holder name: ")

    if name not in accounts:
        print("Account not found.")
        return
    accounts[name].show_balance()


def show_all_accounts():

    if not accounts:
        print("No accounts found.")
        return

    for name, account in accounts.items():

        print(f"\nName: {account.name}")
        print(f"Balance: ${account.balance}")

        if isinstance(account, SavingAccount):
            print(f"Interest Rate: {account.interest_rate}%")

        elif isinstance(account, LoanAccount):
            print(f"Loan Balance: ${account.loan_balance}")


def exit_system():
    print("Thanks for using our service")
    exit()


menu_options = {
    "1": create_account,
    "2": deposit_money,
    "3": withdraw_money,
    "4": show_balance,
    "5": exit_system,
    "6": show_all_accounts
}


def choice():
    while True:
        user_choice = input(
            "\n=== Banking System ===\n"
            "1. Create Account\n"
            "2. Deposit Money\n"
            "3. Withdraw Money\n"
            "4. Show Balance\n"
            "5. Exit\n"
            "6. Show All Accounts\n"
            "Choose: "
        ).strip()

        if user_choice in menu_options:
            menu_options[user_choice]()
        else:
            print("Invalid Try again.")


choice()
