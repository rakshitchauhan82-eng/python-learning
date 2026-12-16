input_str = input("Enter a string: ")
freq = {}

for ch in input_str:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

items = list(freq.items())

for i in range(len(items)):
    for j in range(len(items) - i - 1):
        if items[j][1] < items[j + 1][1]:
            items[j], items[j + 1] = items[j + 1], items[j]

for key, value in items:
    print(f"{key} = {value}")