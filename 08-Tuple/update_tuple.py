numbers = tuple(map(int, input("Enter numbers separated by space: ").split()))
index = int(input("Enter index to update: "))
new_value = int(input("Enter new value: "))

if 0 <= index < len(numbers):
    temp = list(numbers)
    temp[index] = new_value
    numbers = tuple(temp)
    print(f"Tuple after updating: {numbers}")
else:
    print("Index out of range")
    