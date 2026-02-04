import random

# -------------------------------
# کلاس User (کاربر)
# -------------------------------
class User:
    def __init__(self, name, national_id, email):
        self.name = name
        self.national_id = national_id
        self.email = email

    def get_profile(self):
        return f"Name: {self.name}, National ID: {self.national_id}, Email: {self.email}"


# -------------------------------
# کلاس پایه BankAccount (حساب بانکی)
# -------------------------------
class BankAccount:
    all_accounts = []  # سطح کلاس: نگهداری تمام حساب‌ها

    def __init__(self, initial_balance=0):
        self.__account_number = self._generate_account_number()
        self.__balance = initial_balance
        self.history = []  # تاریخچه تراکنش‌ها
        BankAccount.all_accounts.append(self)

    # تولید شماره حساب یکتا
    def _generate_account_number(self):
        return random.randint(100000, 999999)

    # ---------------- متدهای حساب ----------------
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.log_transaction(f"Deposited: {amount}")
        else:
            print("Invalid deposit amount!")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.log_transaction(f"Withdrawn: {amount}")
        else:
            print("Insufficient funds or invalid amount!")

    def get_balance(self):
        return self.__balance

    def get_account_number(self):
        return self.__account_number

    def log_transaction(self, message):
        self.history.append(message)

    def get_history(self):
        return self.history


# -------------------------------
# کلاس CheckingAccount
# -------------------------------
class CheckingAccount(BankAccount):
    def __init__(self, initial_balance=0):
        super().__init__(initial_balance)


# -------------------------------
# کلاس SavingsAccount
# -------------------------------
class SavingsAccount(BankAccount):
    def __init__(self, initial_balance=0):
        super().__init__(initial_balance)

    def apply_interest(self, rate):
        if rate > 0:
            interest = self.get_balance() * rate
            self.deposit(interest)
            self.log_transaction(f"Interest applied: {interest}")


# -------------------------------
# کلاس MultiAccountUser
# -------------------------------
class MultiAccountUser(User):
    def __init__(self, name, national_id, email):
        super().__init__(name, national_id, email)
        self.accounts = []  # ترکیب (Composition): کاربر حساب‌ها رو داره

    def add_account(self, account):
        self.accounts.append(account)

    def get_total_balance(self):
        return sum(account.get_balance() for account in self.accounts)

    def get_account_history(self, account_number):
        for acc in self.accounts:
            if acc.get_account_number() == account_number:
                return acc.get_history()
        return "Account not found!"


# -------------------------------
# تست سیستم
# -------------------------------
if __name__ == "__main__":
    # کاربر جدید
    user1 = MultiAccountUser("Ali", "1234567890", "ali@example.com")

    # ایجاد حساب‌ها
    checking = CheckingAccount(500)
    savings = SavingsAccount(1000)

    # اضافه کردن حساب‌ها به کاربر
    user1.add_account(checking)
    user1.add_account(savings)

    # تراکنش‌ها
    checking.deposit(200)
    checking.withdraw(100)
    savings.apply_interest(0.1)  # 10% سود

    # نمایش اطلاعات
    print(user1.get_profile())
    print("Total Balance:", user1.get_total_balance())

    # نمایش تاریخچه یک حساب
    acc_num = savings.get_account_number()
    print(f"History of account {acc_num}:")
    print(user1.get_account_history(acc_num))
