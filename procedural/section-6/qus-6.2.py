num = int(input("Enter the number ==> "))
print(f"The number is : {(num % 2 == 0 and "Even") or (num % 2 != 0 and "Odd")}")