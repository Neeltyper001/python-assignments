matrix = [[1,2,3], [4,5,6], [7,8,9]]

for each_row in matrix:
    for each_item in each_row:
        print(each_item,end=",")
    print()

print("Sum of each row")

for each_row in matrix:
    print(sum(each_row),end=",")

print()
print("Sum of each column")

pointer = 0
for each_row in matrix:
    sum_of_column = 0
    for each_item in range(0 , len(each_row)):

        sum_of_column += matrix[each_item][pointer]
    print(sum_of_column,end=",")
    pointer += 1




