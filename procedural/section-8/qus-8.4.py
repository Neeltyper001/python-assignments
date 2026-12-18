given_list = [2,34,56,34,23,34,5,2,1,2,3,0]
new_list = []

for each_item in given_list:
    if each_item in new_list: 
        continue
    else: new_list.append(each_item)

print(f"Old list: {given_list} , new list: {new_list}")