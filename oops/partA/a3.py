class Account:

    def __init__(self, owner, balance):    
        self.owner = owner
        self.__balance = balance        

    @property
    def balance(self):
        return self.__balance

    def deposit(self,amount):
        if amount <= 0:
            raise ValueError("Negative deposit not allowed")
        
        else: self.__balance += amount

    def withdraw(self,amount):
        if amount > self.__balance:
            raise ValueError("Insufficient balance")
        else:
            self.__balance -= amount

    @property
    def owner(self):
        return self.__owner

    @owner.setter
    def owner(self, value):
        if value == "":
           raise ValueError("Owner name cannot be empty")

        self.__owner = value

if __name__ == "__main__":
    acc = Account("Prince",1000)
    print(acc.balance)
    print(acc._Account__balance)
    try:
        acc.balance = 0
    except AttributeError:
        print("Cannot set balance directly")

    try:
        print(acc.__balance)
    except AttributeError:
        print("Private !")

