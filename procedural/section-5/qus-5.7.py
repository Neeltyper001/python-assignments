sample_str = "I Love Python"
new_str = ""
splitted_strs = sample_str.split(" ")

for each_splitted_str in splitted_strs:
    new_str+= each_splitted_str[-1::-1]+" "

print(f"Original string: {sample_str} new string: {new_str}")