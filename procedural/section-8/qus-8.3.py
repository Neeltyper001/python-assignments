num_list = [1,2,3,4,5]

num_list.sort()
print(f"Largest {num_list[len(num_list)-1]}, Smallest: {num_list[0]}")

total_sum = 0
for each_num in num_list:
     total_sum += each_num

print(f"Sum: {total_sum} and average: {total_sum / len(num_list)}")