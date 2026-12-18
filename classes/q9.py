class Cart:

    items = list([])

    def __init__(self):
       pass

    @classmethod
    def add_item(self,item):
        if(item.qty == 0):
            print("Cannot have item of 0 quantity")
        
        else: 
            duplicate = False
            # instead of for loop what is the effective way to find the duplicate to update the quantity
            # cuz I dont want to loop for n-items
            for each_item in Cart.items:
                if each_item.name == item.name:
                    duplicate = True   

            if duplicate:
                item.qty += item.qty
            else:
                Cart.items.append(item)            

    @classmethod
    def remove_item(self,name):
        self.items.remove(item.name)
    

    @classmethod
    def apply_coupon(self,code):
        total_price = sum(item.price * item.qty for item in self.items)

        match(code):
            case "SAVE10":
                return  total_price - (total_price * 0.1)
         

            case "FLAT50":
                return  total_price - 50
          
    @classmethod
    def print_bill(self):
        total_price = sum(item.price * item.qty for item in self.items)
        print(total_price)


        

class Item:

    def __init__(self, name, price, qty):
        self.name = name
        self.price = price
        self.qty = qty


Cart.add_item(Item("Pencil" , 45, 3))
Cart.add_item(Item("Rubber" , 25, 3))
Cart.add_item(Item("Rubber" , 25, 9))
Cart.add_item(Item("Notebook" , 95, 3))
print(Cart.apply_coupon("SAVE10"))

Cart.add_item(Item("Pen", 10, 5))
Cart.add_item(Item("Book", 250, 1))
Cart.add_item(Item("Pen", 10, 3))
Cart.apply_coupon("SAVE10")
Cart.print_bill()