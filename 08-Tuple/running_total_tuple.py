numbers = tuple(map(int, input("Enter numbers separated by space: ").split()))
result = ()
total = 0

for i in numbers:
    total += i
    result = result + (total,)

print(f"Running total: {result}")