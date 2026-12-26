tuple1 = tuple(map(int, input("Enter first tuple: ").split()))
tuple2 = tuple(input("Enter second tuple: ").split())

zipped = tuple(zip(tuple1, tuple2))

print(f"Zipped tuple: {zipped}")