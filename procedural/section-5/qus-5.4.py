input_string = str.lower(input("Enter the string ==> "))
reversed_input_string = input_string[-1::-1]
print(f"Is the input string palindrome ? {input_string == reversed_input_string}")