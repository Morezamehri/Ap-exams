from datetime import datetime

class User:
    def __init__(self, #TODO
                 ):
        

    def get_profile(self):
        return {
            #TODO
        }

class BankAccount:
    all_accounts = []

    def __init__(self, #TODO
                 ):
        #TODO

    def deposit(self, #TODO
                ):
        #TODO

    def withdraw(self, #TODO
                 ):
        #TODO

    def get_balance(self):
        return #TODO

    def get_account_number(self):
        return #TODO

    def log_transaction(self, #TODO
                        ):
        #TODO

class CheckingAccount(#TODO
    ):
    #TODO

class SavingsAccount(#TODO
    ):
    #TODO

    def apply_interest(self, rate):
        if rate < 0:
            raise #TODO
        else:
            #TODO
            self.log_transaction(f'Applied interest at rate {rate}, interest amount: {interest}')

class MultiAccountUser(User):
    def __init__(self, #TODO
                 ):
       #TODO

    def add_account(self, #TODO
                    ):
        #TODO

    def get_total_balance(self):
        return #TODO

    def get_account_history(self, #TODO
                            ):
        #TODO
                return #TODO
        raise #TODO
