# when input is directly a non int type
num = input("Enter the number ==> ")
print(type(num))
total_sum = 0
for each_num in num:
    total_sum += int(each_num)

print(f"Sum of digits are: {total_sum} and the reverse is {num[-1::-1]}")

# when input is directly an int type

input_num = int(input("Enter the number ==> "))

output_str = ""
sum_digits = 0
while(input_num > 0):
    remainder = input_num % 10
    input_num //= 10
    sum_digits += remainder
    output_str += str(remainder)

print(f"The output is {sum_digits} as sum of digits and {output_str} as reversed string output")

