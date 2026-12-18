# 14.5 [Medium] Sort a list of words by length, then by last letter, using a lambda key.

words = [
    "fig", "jam", "pea",
    "kiwi", "pear", "plum",
    "apple", "grape", "melon", "mango",
    "banana", "orange"
]

sorted(words, key=lambda x : (len(x), x[len(x)-1]))
print(words)

