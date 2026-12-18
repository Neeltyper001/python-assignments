# map function with lambda
double_items = lambda x: x * 2
upper_string = lambda s: s.upper()
print(list(map(double_items,[4,5,6,3])))
print(list(map(upper_string,["string1","stringifs2","stringdsw3w3"])))