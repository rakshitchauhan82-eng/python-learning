set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))

union = set1 | set2

print(f"Union is: {union}")