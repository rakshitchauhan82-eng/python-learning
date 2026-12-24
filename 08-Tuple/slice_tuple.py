numbers = tuple(map(int, input("Enter numbers separated by space: ").split()))

print(f"First 3 elements: {numbers[:3]}")
print(f"Last 3 elements: {numbers[-3:]}")
print(f"Reversed tuple: {numbers[::-1]}")