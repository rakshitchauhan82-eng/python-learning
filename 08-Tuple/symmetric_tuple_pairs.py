n = int(input("Enter number of pairs: "))
pairs = []

for i in range(n):
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    pairs.append((a, b))

result = []

for i in range(len(pairs)):
    for j in range(i + 1, len(pairs)):
        if pairs[i][0] == pairs[j][1] and pairs[i][1] == pairs[j][0]:
            result.append(pairs[i])

print(f"Symmetric pairs: {result}")