print("\n#Exercise 2 – Bank Account")

#Create a BankAccount class with:
#- Private variable __balance.
#- Constructor accepting initial balance.
#- Method deposit(amount).
#- Method withdraw(amount).
#- Method get_balance().
#- Deposit and withdrawal amounts must be positive.
#- Withdrawal must not exceed available balance.

class BankAccount:
    def __init__(self,balance):
        self.__balance=balance

    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print("Deposited: ",amount)
        else:
            print("Invalid deposit amount!!!")
    def withdraw(self,amount):
        if amount>0:
            if self.__balance>= amount:
                self.__balance-=amount
                print("Withdrawn: ",amount)
            else:
                print("Insufficient balance amount!!! Available Balance is ",self.__balance)
        else:
            print("Invalid withdraw amount!!!")
    
    def get_balance(self):
        return self.__balance

account=BankAccount(10000.0)

print("Initial Account Balance: ",account.get_balance())

account.deposit(5000.0)
print("Account balance after 5000 deposit: ",account.get_balance())

account.withdraw(3000.0)
print("Account balance after withdrawing 3000 is: ",account.get_balance())

account.withdraw(20000.0)
print("Verify Account balance after withdrawing 20000 is: ",account.get_balance())