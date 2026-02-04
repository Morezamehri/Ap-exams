from datetime import datetime

# Represents a basic user with name, national ID, and email
class User:
    def __init__(self, name, national_id, email):
        # TODO: store the name, national ID, and email in instance variables
        pass

    def get_profile(self):
        return {
            # TODO: return a dictionary with user information (name, national ID, email)
        }

# Base class for bank accounts
class BankAccount:
    all_accounts = []  # Class-level list to store all account instances

    def __init__(self, account_number, initial_balance=0):
        # TODO:
        # - store the account number and balance as private variables (__account_number, __balance)
        # - initialize an empty list for transaction history
        # - add this account instance to the all_accounts list
        pass

    def deposit(self, amount):
        # TODO:
        # - if amount > 0, increase the balance and log the transaction
        # - else, raise a ValueError
        pass

    def withdraw(self, amount):
        # TODO:
        # - if balance is enough, subtract the amount and log the transaction
        # - else, raise a ValueError
        pass

    def get_balance(self):
        # TODO: return the current private balance
        return # TODO

    def get_account_number(self):
        # TODO: return the private account number
        return # TODO

    def log_transaction(self, message):
        # TODO:
        # - get the current timestamp using datetime.now().isoformat()
        # - append the message with timestamp to the history list
        pass

# Represents a checking account (inherits from BankAccount)
class CheckingAccount(BankAccount):
    # TODO: initialize using the superclass constructor
    pass

# Represents a savings account with interest capability
class SavingsAccount(BankAccount):
    # TODO: initialize using the superclass constructor
    pass

    def apply_interest(self, rate):
        if rate < 0:
            raise # TODO: raise ValueError with an appropriate message
        else:
            # TODO:
            # - calculate interest by multiplying balance and rate
            # - deposit the interest into the account
            # - log the transaction with rate and interest amount
            pass

# Represents a user with multiple bank accounts (inheritance + composition)
class MultiAccountUser(User):
    def __init__(self, name, national_id, email):
        # TODO:
        # - initialize using the superclass constructor
        # - create an empty list to store multiple accounts
        pass

    def add_account(self, account):
        # TODO: add the given account to the list of accounts
        pass

    def get_total_balance(self):
        # TODO: return the total balance by summing all account balances
        return # TODO

    def get_account_history(self, account_number):
        # TODO:
        # - search for the account with the matching number
        # - if found, return its history
        # - if not, raise ValueError("Account not found")
        return # TODO
        raise # TODO
