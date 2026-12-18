def rec_sum(num):
    if num == 0:
        return 0    
    return num + rec_sum(num - 1)

print(rec_sum(3))