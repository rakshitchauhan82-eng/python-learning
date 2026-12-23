numbers = tuple(map(int, input("Enter numbers separated by space: ").split()))
target = int(input("Enter number to find: "))

if target in numbers:
    print(f"{target} appears {numbers.count(target)} times")
    print(f"First position of {target}: {numbers.index(target)}")
else:
    print(f"{target} is not present in the tuple")