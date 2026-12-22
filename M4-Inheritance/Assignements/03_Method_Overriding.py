#Exercise 3 – Method overriding

#Create a parent class BankAccount:
#- Method account_type() prints General Bank Account.
#Create two child classes:
#- SavingsAccount
#- CurrentAccount
#Override account_type() in each child.

class BankAccount:
    def account_type(self):
        print("General Bank Account")

class SavingsAccount(BankAccount):
    def account_type(self):
        super().account_type()
        print("Savings Bank Account")

class CurrentAccount(BankAccount):
    def account_type(self):
        print("Current Bank Account")

sa=SavingsAccount()
sa.account_type()

ca=CurrentAccount()
ca.account_type()