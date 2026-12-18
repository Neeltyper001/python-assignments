    class Money:

        def __init__(self, money):
            self.money = money

        def __str__(self):
            return f"{self.money}"

        def __repr__(self):
            return f"Money({self.money})"

        def __add__(self, other_obj):
            return Money(self.money + other_obj.money)

        def __eq__(self, other_obj):
            return  self.money == other_obj.money

        def __lt__(self, other_obj):
            return self.money < other_obj.money

    class Basket:
        def __init__(self, items=None):
            self.items = []

        def __len__(self):
            return len(self.items)
        
        def __contains__(self,item):
            return item in self.items

        def __bool__(self):
            return len(self.items) == 0

if __name__ == "__main__":  
    a,b = Money(100), Money(50)
    print(f"{a + b}")
    print(a == Money(100))
    print(a < b)
    print(sorted([a,b]))