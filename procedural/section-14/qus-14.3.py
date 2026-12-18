# filter function 

num_list = [4,5,6,3]
str_list = ["sng1","stringifs2","stringdsw3w3","boa"]

filter_even = lambda x: x % 2 == 0
filter_long = lambda s: len(s) <= 4

print(list(filter(filter_even, num_list)))
print(list(filter(filter_long, str_list))) 

