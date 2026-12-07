n = int(input("Enter n: "))
numbers = list(map(int, input("Enter numbers separated by space: ").split()))

missing = set(range(1, n + 1)) - set(numbers)

print(f"Missing numbers: {sorted(missing)}")