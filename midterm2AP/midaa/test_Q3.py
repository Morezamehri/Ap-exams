import pytest
from Q3 import User, BankAccount, CheckingAccount, SavingsAccount, MultiAccountUser


def test_user_profile():
    u = User("Ali", "1234567890", "ali@example.com")
    profile = u.get_profile()
    assert profile['Name'] == "Ali"

def test_create_checking_account():
    c = CheckingAccount("CHK123", 1000)
    assert c.get_balance() == 1000

def test_create_savings_account():
    s = SavingsAccount("SAV123", 500)
    assert s.get_balance() == 500

def test_deposit():
    acc = CheckingAccount("CHK001", 100)
    acc.deposit(50)
    assert acc.get_balance() == 150

def test_withdraw():
    acc = CheckingAccount("CHK002", 200)
    acc.withdraw(100)
    assert acc.get_balance() == 100

def test_withdraw_insufficient():
    acc = CheckingAccount("CHK003", 50)
    with pytest.raises(ValueError):
        acc.withdraw(100)

def test_deposit_negative():
    acc = CheckingAccount("CHK004")
    with pytest.raises(ValueError):
        acc.deposit(-10)

def test_savings_interest():
    s = SavingsAccount("SAV001", 1000)
    s.apply_interest(0.1)
    assert round(s.get_balance(), 2) == 1100

def test_add_account_to_user():
    user = MultiAccountUser("Sara", "112233", "sara@mail.com")
    acc = CheckingAccount("CHK005", 300)
    user.add_account(acc)
    assert user.get_total_balance() == 300

def test_get_account_history():
    acc = CheckingAccount("CHK006", 100)
    acc.deposit(50)
    assert len(acc.history) == 1
    assert "Deposited 50" in acc.history[0]


def test_user_multiple_accounts_total_balance():
    u = MultiAccountUser("Reza", "223344", "reza@mail.com")
    acc1 = CheckingAccount("RZ1", 500)
    acc2 = SavingsAccount("RZ2", 1500)
    u.add_account(acc1)
    u.add_account(acc2)
    assert u.get_total_balance() == 2000

def test_savings_interest_negative_rate():
    s = SavingsAccount("SAVNEG", 1000)
    with pytest.raises(ValueError):
        s.apply_interest(-0.05)

def test_all_accounts_class_variable():
    count_before = len(BankAccount.all_accounts)
    acc = CheckingAccount("GLOBALCHK", 700)
    assert len(BankAccount.all_accounts) == count_before + 1

def test_multiple_transactions_history():
    acc = SavingsAccount("MULTI", 100)
    acc.deposit(200)
    acc.withdraw(50)
    acc.apply_interest(0.1)
    assert len(acc.history) == 4  

def test_composition_vs_inheritance():
    u = MultiAccountUser("Amin", "445566", "amin@mail.com")
    assert isinstance(u, User)
    assert hasattr(u, 'accounts')

def test_get_account_by_number_success():
    u = MultiAccountUser("Kimia", "998877", "kimia@mail.com")
    acc = CheckingAccount("K001", 400)
    u.add_account(acc)
    history = u.get_account_history("K001")
    assert isinstance(history, list)

def test_get_account_by_number_failure():
    u = MultiAccountUser("Kimia", "998877", "kimia@mail.com")
    acc = CheckingAccount("K001", 400)
    u.add_account(acc)
    with pytest.raises(ValueError):
        u.get_account_history("XYZ404")

def test_secure_private_balance():
    acc = BankAccount("PRIVATE001", 1000)
    with pytest.raises(AttributeError):
        _ = acc.__balance

def test_secure_private_account_number():
    acc = BankAccount("PRIVATE002", 1000)
    with pytest.raises(AttributeError):
        _ = acc.__account_number

def test_mass_account_balance_check():
    u = MultiAccountUser("GroupTest", "123123", "group@test.com")
    for i in range(10):
        acc = CheckingAccount(f"GT{i}", i * 100)
        u.add_account(acc)
    assert u.get_total_balance() == 4500
