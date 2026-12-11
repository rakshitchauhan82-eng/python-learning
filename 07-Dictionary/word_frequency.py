input_str = input("Enter a sentence: ")
words = input_str.split()
freq = {}

for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

for key in freq:
    print(f"{key} = {freq[key]}")