words = input("Enter a sentence: ").split()
unique = {}

for word in words:
    unique[word] = True

result = " ".join(unique.keys())

print(f"Sentence after removing duplicates: {result}")