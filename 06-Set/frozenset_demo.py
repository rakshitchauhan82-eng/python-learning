numbers = frozenset(map(int, input("Enter numbers separated by space: ").split()))

print(f"Frozenset is: {numbers}")

try:
    numbers.add(10)
except AttributeError:
    print("Cannot add to a frozenset")