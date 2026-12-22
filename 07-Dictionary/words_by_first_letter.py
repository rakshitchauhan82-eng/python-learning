words = input("Enter a sentence: ").lower().split()
groups = {}

for word in words:
    first = word[0]

    if first in groups:
        groups[first].append(word)
    else:
        groups[first] = [word]

letters = list(groups.keys())

for i in range(len(letters)):
    for j in range(len(letters) - i - 1):
        if letters[j] > letters[j + 1]:
            letters[j], letters[j + 1] = letters[j + 1], letters[j]

for letter in letters:
    print(f"{letter}: {groups[letter]}")