set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))

sym_diff = set1 ^ set2

print(f"Symmetric difference is: {sym_diff}")