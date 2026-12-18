from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
            pass

    def receipt(self, amount):
        pass


class UPI(PaymentMethod):

    def __init__(self, amount):
            self.amount = amount

    def pay(self):
            print(f"Rs. {self.amount} is paid using {type(self).__name__}")

class CreditCard(PaymentMethod):

    def __init__(self, amount):
            self.amount = amount

    def pay(self):
            print(f"Rs. {self.amount + (self.amount * 0.02)} is paid using {type(self).__name__}")

class NetBanking(PaymentMethod):

    def __init__(self, amount):
            self.amount = amount

    def pay(self):
            print(f"Rs. {self.amount + 10} is paid using {type(self).__name__}")

if __name__ == "__main__":
        for each_mode in [UPI(1000), CreditCard(1000), NetBanking(1000)]:
        each_mode.pay()

        try:
        direct_payment_method = PaymentMethod()
        except TypeError as e:
        print("TypeError:", e)

