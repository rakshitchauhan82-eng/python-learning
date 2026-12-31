tuple1 = tuple(map(int, input("Enter first tuple: ").split()))
tuple2 = tuple(map(int, input("Enter second tuple: ").split()))
common = ()

for i in tuple1:
    if i in tuple2 and i not in common:
        common = common + (i,)

print(f"Common elements: {common}")