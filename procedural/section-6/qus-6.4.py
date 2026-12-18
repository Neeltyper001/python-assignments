year = int(input("Enter the year ==> "))
if year % 400 == 0 and year % 100:
    print(f"A leap year")
elif year % 4 == 0:
    print(f"A leap year")
else: 
    print(f"Not a leap year")
