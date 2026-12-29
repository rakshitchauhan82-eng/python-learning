tuples = [(6, 12), (5, 10), (9, 18), (4, 7)]
k = int(input("Enter k: "))
result = []

for t in tuples:
    all_divisible = True

    for item in t:
        if item % k != 0:
            all_divisible = False
            break

    if all_divisible:
        result.append(t)

print(f"Tuples divisible by {k}: {result}")