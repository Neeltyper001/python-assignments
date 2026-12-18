for num in range(1,100):
    if num < 10 and num % 2 != 0:
        continue
    elif num % 7 == 0:
        break
    else: print(num,end=",")
    
        