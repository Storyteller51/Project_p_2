
from Z1 import *
if __name__ == "__main__":
    acc = BankAccount("Иван", 1000)
    print(acc)
    acc.deposit(500)
    acc.withdraw(200)
    print("После операций:", acc.balance)

    try:
        acc.balance = 1_000_000
    except AttributeError as e:
        print( e)
    print( acc.balance)

    acc.__balance = 1
    print( acc.__balance)
    print( acc.balance)  


    sav = SavingsAccount("Мария", 10000, interest_rate=0.05)
    print("До:", sav.balance)
    sav.apply_interest()
    print("После:", sav.balance)  # 10500.0

    cred = CreditAccount("Пётр", 1000, credit_limit=5000)
    print(cred.balance, "Доступный лимит:", cred.credit_limit)

    cred.withdraw(3000)   
    print(cred.balance)

    cred.withdraw(80000)   
    print(cred.balance)

    acc.deposit(-50)
    print(sav.balance)