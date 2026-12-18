given_sentence = str.lower("Hello hello How are you I am fine and you")
words = given_sentence.split(" ")
words_dict = {}

for word in words:    
    if word in words_dict:
        words_dict[word] += 1
    else:
        words_dict[word] = 1

print(words_dict)
