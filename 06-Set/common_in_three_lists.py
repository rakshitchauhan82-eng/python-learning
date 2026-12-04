list1 = set(map(int, input("Enter first list: ").split()))
list2 = set(map(int, input("Enter second list: ").split()))
list3 = set(map(int, input("Enter third list: ").split()))

common = list1 & list2 & list3

print(f"Common elements: {common}")