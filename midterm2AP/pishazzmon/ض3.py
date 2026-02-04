from datetime import datetime

class User:
    def __init__(self, name, national_id, email):
        self.name = name
        self.national_id = national_id
        self.email = email

    def get_profile(self):
        return {
            'Name': self.name,
            'NationalID': self.national_id,
            'Email': self.email
        }

class BankAccount:
    all_accounts = []

    def __init__(self, account_number, balance=0):
        self.__account_number = account_number
        self.__balance = balance
        self.history = []
        BankAccount.all_accounts.append(self)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self.log_transaction(f"Deposited {amount}")

    def withdraw(self, amount):
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount
        self.log_transaction(f"Withdrew {amount}")

    def get_balance(self):
        return self.__balance

    def get_account_number(self):
        return self.__account_number

    def log_transaction(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append(f"{timestamp} - {message}")

class CheckingAccount(BankAccount):
    pass

class SavingsAccount(BankAccount):
    def apply_interest(self, rate):
        if rate < 0:
            raise ValueError("Interest rate must be non-negative.")
        interest = self.get_balance() * rate
        self.deposit(interest)
        self.log_transaction(f'Applied interest at rate {rate}, interest amount: {interest}')

class MultiAccountUser(User):
    def __init__(self, name, national_id, email):
        super().__init__(name, national_id, email)
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)

    def get_total_balance(self):
        return sum(account.get_balance() for account in self.accounts)

    def get_account_history(self, account_number):
        for acc in self.accounts:
            if acc.get_account_number() == account_number:
                return acc.history
        raise ValueError("Account not found.")
