total_lines = int(input("Enter the total number of lines: "))

for line in range(total_lines+1):
    for star in range(line):
        print("*",end="")
    print()