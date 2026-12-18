def outer():
    x = 2
    print(x)
    def inner():
        # changing the variable of the outer function
        nonlocal x
        x +=1
        
    inner()
    print(x)

outer()
