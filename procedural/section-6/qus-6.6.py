print("*"*30)
print("*1. Addition *")
print("*2. Difference *")
print("*3. Multiplication *")
print("*4. Division *")
operation = int(input("Enter the operation ==> "))
number_1 = int(input("Enter the number 1 ==> "))
number_2 = int(input("Enter the number 2 ==> "))

if operation == 1:
    # addition
    print(f"Addtion of {number_1} and {number_2} is {number_1 + number_2}")

elif operation == 2:
    # Subtraction
    print(f"Difference of {number_1} and {number_2} is {number_1 - number_2}")
elif operation == 3:
    # Multiplication
    print(f"Multiplication of {number_1} and {number_2} is {number_1 * number_2}")
elif operation == 4:
    # Division
    if number_2 == 0:
        print("Not defined")
    else:
        print(f"Division of {number_1} and {number_2} is {number_1 // number_2}")
