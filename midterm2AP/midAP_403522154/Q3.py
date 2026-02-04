from datetime import datetime

class User:
    def __init__(self, name, shomaremelli, email):
        self.name = name
        self.shomaremelli = shomaremelli
        self.email = email

    def get_profile(self):
        return {
            'Name': self.name,
            'shomareh melli': self.shomaremelli,
            'email': self.email
        }

class BankAccount:
    all_accounts = []
    def __init__(self, shomare_hesab, mojodi=0):
        self.__shomare_hesab = shomare_hesab
        self.__mojodi = mojodi
        self.history = []
        BankAccount.all_accounts.append(self)

    def deposit(self, baghi):
        if baghi <= 0:
            raise ValueError("variz bayad mosbat bashe!!!")
        self.__mojodi += baghi
        self.log_transaction(f"Deposited {baghi}")

    def withdraw(self, baghi):
        if baghi > self.__mojodi:
            raise ValueError("bardasht motabar nist")
        self.__mojodi -= baghi
        self.log_transaction(f"bardasht shod mablagh: {baghi}")

    def get_balance(self):
        return self.__mojodi

    def get_account_number(self):
        return self.__shomare_hesab

    def log_transaction(self, message):
        time_alan = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append(f"{time_alan} - {message}")

class CheckingAccount(BankAccount):
    pass

class SavingsAccount(BankAccount):
    def apply_interest(self, rate):
        if rate < 0:
            raise ValueError("rate nabayad manfi bashe")
        zarb = self.get_balance() * rate
        self.deposit(zarb)
        self.log_transaction(f'Applied interest at rate {rate}, interest amount: {zarb}')
class MultiAccountUser(User):
    def __init__(self, name, shomaremelli, email):
        super().__init__(name, shomaremelli, email)
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)

    def get_total_balance(self):
        sum = 0
        for account in self.accounts:
            sum += account.get_balance()
        return sum

    def get_account_history(self, shomareh_hesab):
        for acount in self.accounts:
            if acount.get_account_number() == shomareh_hesab:
                return acount.history
        raise ValueError("acount nistesh")
