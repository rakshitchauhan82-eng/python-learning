list1 = set(map(int, input("Enter first list: ").split()))
list2 = set(map(int, input("Enter second list: ").split()))

result = list1 ^ list2

print(f"Elements in only one list: {sorted(result)}")