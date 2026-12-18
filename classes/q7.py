class Product:

    def __init__(self,name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    
    def __str__(self):
        return f"{self.name} | {self.price} | Qty{self.quantity}"
    
    def __repr__(self):
        return f"{Product(self.name,self.price,self.quantity)}"
    
    def total_value(self):
        return self.price * self.quantity

    def sell(self,n):
        if(n > self.quantity):
            print("Insuffient Stock value to provide")
        
        else:
            self.quantity -= n


product1 = Product("Pen", 10 ,5)
product2 = Product("Pencil", 10 ,6)
product3 = Product("Brush", 10 ,1)
product4 = Product("Notebook", 12 ,5)
product5 = Product("Milk", 76 ,2)
product6 = Product("Eraser", 10 ,9)

products = list([product1, product2, product3, product4, product5, product6])

for product in products:
    print(product)

total_stock_value = 0

for product in products:
    total_stock_value += product.price * product.quantity

print(f"Total stock value: {total_stock_value}")
products[0].sell(3)
products[1].sell(20)

