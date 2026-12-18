def fac(n):
    if n == 0:
        return 1
    if n == 1:
        return 1
    else: 
        n = n * fac(n-1)
        return n

print(fac(5))
