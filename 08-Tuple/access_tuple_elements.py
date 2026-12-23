numbers = tuple(map(int, input("Enter numbers separated by space: ").split()))
index = int(input("Enter index: "))

print(f"First element: {numbers[0]}")
print(f"Last element: {numbers[-1]}")

if 0 <= index < len(numbers):
    print(f"Element at index {index}: {numbers[index]}")
else:
    print("Index out of range")