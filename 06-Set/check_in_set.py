numbers = set(map(int, input("Enter numbers separated by space: ").split()))
target = int(input("Enter number to check: "))

if target in numbers:
    print(f"{target} is present in the set")
else:
    print(f"{target} is not present in the set")