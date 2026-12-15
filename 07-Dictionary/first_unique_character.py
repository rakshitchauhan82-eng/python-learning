input_str = input("Enter a string: ")
freq = {}

for ch in input_str:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

found = False

for ch in input_str:
    if freq[ch] == 1:
        print(f"First unique character is: {ch}")
        found = True
        break

if not found:
    print("No unique character")