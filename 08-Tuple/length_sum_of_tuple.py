numbers = tuple(map(int, input("Enter numbers separated by space: ").split()))
total = 0

for i in numbers:
    total += i

print(f"Length of the tuple: {len(numbers)}")
print(f"Sum of the tuple: {total}")