for each_num in range(2, 100):
    prime = True
    if each_num == 2:
        print(each_num,end=",")
    
    else: 
        for sub_num in range (2,each_num):
            if each_num % sub_num == 0:
                prime = False
        
        if prime:
            print(each_num,end=",")