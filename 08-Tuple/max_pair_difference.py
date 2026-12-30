n = int(input("Enter number of pairs: "))
pairs = []

for i in range(n):
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    pairs.append((a, b))

if len(pairs) == 0:
    print("No pairs")
else:
    best_pair = pairs[0]
    best_diff = abs(pairs[0][0] - pairs[0][1])

    for p in pairs:
        diff = abs(p[0] - p[1])

        if diff > best_diff:
            best_diff = diff
            best_pair = p

    print(f"Pair with largest difference: {best_pair}")
    print(f"Difference: {best_diff}")