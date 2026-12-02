class BankAccount:
    def __init__(self, account_name, balance=0):
        self.account_name = account_name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew: {amount}. New balance: {self.balance}")
        else:
            print("Withdrawal amount must be positive and less than or equal to the current balance.")

    def check_balance(self):
        print(f"Account Name: {self.account_name}, Balance: {self.balance}")

    def display_info(self):
        print(f"Account Name: {self.account_name}")
        print(f"Balance: {self.balance}")

account_1 = BankAccount(account_name="John Doe", balance=1000)
account_1.deposit(500)
account_1.withdraw(200)