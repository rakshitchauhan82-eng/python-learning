n = int(input("Enter number of pairs: "))
pairs = []

for i in range(n):
    key = input("Enter key: ")
    value = int(input("Enter value: "))
    pairs.append((key, value))

groups = {}

for key, value in pairs:
    if key in groups:
        groups[key].append(value)
    else:
        groups[key] = [value]

for key in groups:
    print(f"{key}: {groups[key]}")