print("\n#Example2: Access Modifiers/Levels")

class BankAccount:
    def __init__(self,name):
        self.name=name
        self._bank="PyBank"

class SavingBank(BankAccount):
    def __init__(self,name, balance):
        super().__init__(name)
        self.__balance=balance

    def deposit(self, amount):
        if amount>0:
            self.__balance+=amount

    def getBalance(self):
        return self.__balance

saving=SavingBank("Arjun",1000) 
print("Accessing public variable: ",saving.name)              #'Arjun' allowed
print("Accessing protected variable: ",saving._bank)             #'PyBank' allowed
print("Accessing private variable indirectly: ",saving.getBalance())      #proper way to access private data '__balance'

#print(saving.__balance)         #Direct access fails: AttributeError

#Name mangling still allows access if forced:
print("Accessing private variable using Name Mangling: ",saving._SavingBank__balance)