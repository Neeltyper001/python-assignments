number_1= int(input("Enter the 1st number ==> "))
number_2= int(input("Enter the 2nd number ==> "))
number_3= int(input("Enter the 3rd number ==> "))

if(number_1 > number_2):
    if(number_1 > number_3):
        print(f"{number_1} is largest")
    else:
        print(f"{number_3} is largest")
elif(number_2 > number_3):
    print(f"{number_2} is largest")
else:
    print(f"{number_3} is largest")

# Ternary form
print("Ternary form style")
print(f"{number_1 if number_1 > number_2 and number_1 > number_3 else number_2 if number_2 > number_3 else number_3}")