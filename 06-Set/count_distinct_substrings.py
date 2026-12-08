input_str = input("Enter a string: ")
substrings = set()

for i in range(len(input_str)):
    for j in range(i + 1, len(input_str) + 1):
        substrings.add(input_str[i:j])

print(f"Number of distinct substrings: {len(substrings)}")