words = input("Enter words separated by space: ").split()
groups = {}

for word in words:
    key = "".join(sorted(word))

    if key in groups:
        groups[key].append(word)
    else:
        groups[key] = [word]

for key in groups:
    print(groups[key])