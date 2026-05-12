word = input("Enter a word: ")

first = word[0]
last = word[-1]
middle = word[1:-1]

word = last + middle + first

print("New word:", word)