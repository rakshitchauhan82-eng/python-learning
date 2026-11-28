numbers = list(map(int, input("Enter numbers separated by space: ").split()))
duplicates = []

for i in numbers:
    if numbers.count(i) > 1 and i not in duplicates:
        duplicates.append(i)

print(f"Duplicate numbers: {duplicates}")