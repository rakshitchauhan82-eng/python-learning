numbers = tuple(map(int, input("Enter numbers separated by space: ").split()))
target = int(input("Enter target sum: "))
pairs = []

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            pairs.append((numbers[i], numbers[j]))

print(f"Pairs with sum {target}: {pairs}")