input_str = input("Enter a sentence: ")
words = input_str.split()
groups = {}

for word in words:
    length = len(word)

    if length in groups:
        groups[length].append(word)
    else:
        groups[length] = [word]

print(groups)