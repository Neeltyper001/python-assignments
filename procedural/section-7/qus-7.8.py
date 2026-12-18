input_N = int(input("Enter the number here ==> "))

for each_num in range(input_N):
    if each_num == 0:
        print(each_num,end=",")
    
    elif each_num == 1:
        print(each_num,end=",")
    else:
        print(f"{(each_num - 1) + (each_num - 2)}",end=",")