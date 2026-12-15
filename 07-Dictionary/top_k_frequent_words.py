input_str = input("Enter a sentence: ")
k = int(input("Enter k: "))
words = input_str.split()
freq = {}

for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

items = list(freq.items())

for i in range(len(items)):
    for j in range(len(items) - i - 1):
        if items[j][1] < items[j + 1][1]:
            items[j], items[j + 1] = items[j + 1], items[j]

for i in range(min(k, len(items))):
    print(f"{items[i][0]} = {items[i][1]}")