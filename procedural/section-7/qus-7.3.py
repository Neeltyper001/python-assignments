number = int(input("Enter the number ==> "))
total_sum = 0
factorial = 1

for each_num in range(1, number+1):
    total_sum += each_num
    factorial *= each_num

print(f"Sum of {number} natural numbers is: {total_sum} and factorial is: {factorial}")