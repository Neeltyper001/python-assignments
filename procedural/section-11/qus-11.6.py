def is_prime(n):
    if(n == 2):
        return 2
    for num in range(2,n):
        if n % num == 0:
            return
    return n   

for num in range(2,51):
    if is_prime(num):
        print(num,end=",")
