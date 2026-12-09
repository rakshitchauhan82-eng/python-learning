words = input("Enter words separated by space: ").split()
keys_done = []

print("Anagram groups:")

for word in words:
    key = "".join(sorted(word))

    if key not in keys_done:
        keys_done.append(key)
        group = []

        for other in words:
            if "".join(sorted(other)) == key:
                group.append(other)

        print(group)