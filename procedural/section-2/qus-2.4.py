# Memory Address
y = 12
x = y
# Printing their ids
print(f"id of x: {id(x)} and id of y: {id(y)}") # same ids

# changing x by assigning x = 14
x = 14
print(f"id of x: {id(x)} and id of y: {id(y)}") # id change