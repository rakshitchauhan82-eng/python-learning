numbers = set(map(int, input("Enter numbers separated by space: ").split()))
target = int(input("Enter number to remove: "))

if target in numbers:
    numbers.remove(target)
    print(f"Set after removing: {numbers}")
else:
    print(f"{target} is not present in the set")
    