list1 = list(map(int, input("Enter first list: ").split()))
list2 = list(map(int, input("Enter second list: ").split()))
result = []

for i in list1:
    if i in list2:
        result.append(i)
        list2.remove(i)

print(f"Intersection is: {result}")