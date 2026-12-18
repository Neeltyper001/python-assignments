class BankAccount:
    def __init__(self, name, balance=1000):
        self.name = name
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            print("Cannot enter negative or zero account")
        
        else: 
            self.balance += amount
            self.transactions.append(("deposit",amount))

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
        
        else:
            self.balance -= amount
            self.transactions.append(("withdraw", amount))

    def statement(self):
        for transaction in self.transactions:
            print(f"{transaction[0]} {transaction[1]}")

if __name__ == "__main__":
    acc = BankAccount("Asha")
    acc.deposit(500)
    acc.withdraw(2000)
    acc.withdraw(300)
    acc.statement()
    print(acc.balance)