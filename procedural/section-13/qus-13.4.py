# reverse the string

def rec_rev(given_string):
    if len(given_string) == 1:
        return given_string[0] 
        
    the_string =  rec_rev(given_string[1:]) + given_string[0]    
    return the_string

given_string = "Madam"
reversed_string = rec_rev(given_string)
print(reversed_string)

# Palindrome check

print("Palindrome" if given_string.lower() == reversed_string.lower() else "Not Palindrome")