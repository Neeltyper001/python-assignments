import re 
paragraph = """Python is fun. Python is powerful, and Python is easy to learn.
Learning Python is fun because Python makes hard tasks simple.
Practice makes Python easier, and daily practice makes you better at Python!"""

words = re.findall(r'\b\w+\b', paragraph.lower())

words_dict = dict()
words_set = set()

for the_word in words:    
    if the_word.lower() not in words_set:
        words_dict[the_word.lower()] = 1
        words_set.add(the_word.lower())
    else:
        words_dict[the_word.lower()] += 1

top = sorted(words_dict.items(), key = lambda item: item[1], reverse = True)

print(f"The top three common words are: ")
for each_tuple in top[:3]:
    print(f"{each_tuple[0]} : {each_tuple[1]}")




