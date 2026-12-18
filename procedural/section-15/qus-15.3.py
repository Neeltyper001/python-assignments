counter = 2

def incr_counter():
    global counter #UnboundLocalError: cannot access local variable 'counter' where it is not associated with a value
    counter +=1

print(counter)
incr_counter()
print(counter)

