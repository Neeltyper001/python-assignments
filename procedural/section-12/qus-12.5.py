def add(x, lst = None): 
    lst = []   
    lst.append(x)
    return lst

a = add(34)
b = add(323)

print(f"id of a: {id(a)} and id of b: {id(b)}")
print(id(a) == id(b))