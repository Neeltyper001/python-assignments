from datetime import datetime
import json

class Product:
    def __init__(self, name, price, qty, added_date = datetime.now().strftime("%H:%M:%S")):
        self.name = name
        self.price = price
        self.qty = qty               
        self.added_date = added_date


    def __repr__(self):
        return f"({self.name} | {self.price} | {self.price} | {self.qty} | {self.added_date})"

def load_products(filename):
    try:
        with open(filename) as file_obj:
            json_products =  json.load(file_obj)
            return list(map(lambda each_prod : from_dict(each_prod), json_products ))

    except FileNotFoundError as e:
        print(e)
    except Exception as e1:
        print(e1)
    

def from_dict(dict_data):
        name, price, qty, added_date = dict_data.values()
        return Product(name,price,qty,added_date)
    

def to_dict(each_prod):
    return {"name": each_prod.name, "price": each_prod.price, "qty": each_prod.qty, "added_date": each_prod.added_date}



def save_products(products,filename):
    try:
        # dict_products = list(map(lambda each_prod: to_dict(each_prod), products))
        dict_products = list(map(lambda each_prod: each_prod.__dict__, products))
        with open(filename,"w") as file_obj:
            json.dump(dict_products,file_obj)

    except FileNotFoundError as e:
        print(e)
        
    except Exception as e1:
        print("Other exception block")
        print(e1)

if __name__ == "__main__":
    FILE_NAME = "product.json"

    products = []
    products.append(Product("Pen", 10, 2))
    products.append(Product("Notebook", 70, 1))
    products.append(Product("Pouch", 1, 45))
    save_products(products,FILE_NAME)
    print(load_products(FILE_NAME))