numbers = set(map(int, input("Enter set: ").split()))
to_add = list(map(int, input("Enter numbers to add: ").split()))
to_remove = set(map(int, input("Enter numbers to remove: ").split()))

numbers.update(to_add)
print(f"After update: {numbers}")

numbers.difference_update(to_remove)
print(f"After difference_update: {numbers}") 