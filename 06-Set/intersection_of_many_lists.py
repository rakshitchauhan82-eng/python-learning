n = int(input("Enter number of lists: "))
result = set()

for i in range(n):
    current = set(map(int, input(f"Enter list {i + 1}: ").split()))

    if i == 0:
        result = current
    else:
        result = result & current

print(f"Common elements: {sorted(result)}")