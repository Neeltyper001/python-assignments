def is_even(num):
    return True if num % 2 == 0 else False
print("Even numbers: ")
for num in range(1,21):
    if is_even(num):
        print(num,end=",")
    else: continue