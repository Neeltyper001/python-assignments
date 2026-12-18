dict_sample = { "name" : "Nelson" , "age" : 45, "hobby": "Singing"}

print(dict_sample.get('color')) # returns None in case the given key is not found in the dictionary
print(dict_sample['color']) # raises key error