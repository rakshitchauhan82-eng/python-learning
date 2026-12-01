numbers = set(map(int, input("Enter numbers separated by space: ").split()))
new_number = int(input("Enter number to add: "))

numbers.add(new_number)

print(f"Set after adding: {numbers}")