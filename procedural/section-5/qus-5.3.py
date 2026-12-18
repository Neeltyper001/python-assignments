input_string = input("Enter the string ==> ")
vowels = ["A","E","I","O","U","a","e","i","o","u"]
vowel_count = 0
for ch in range(len(input_string)):
    if input_string[ch] in vowels:
        vowel_count += 1

print(vowel_count)