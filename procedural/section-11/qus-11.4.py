def return_largest(given_list):
    given_list.sort()
    return given_list[len(given_list) -1]

given_list = [2,1,93,23,4,7,8]
print(return_largest(given_list))