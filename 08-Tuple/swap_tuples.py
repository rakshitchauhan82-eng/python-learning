tuple1 = tuple(map(int, input("Enter first tuple: ").split()))
tuple2 = tuple(map(int, input("Enter second tuple: ").split()))

tuple1, tuple2 = tuple2, tuple1

print("After swapping:")
print(f"First tuple: {tuple1}")
print(f"Second tuple: {tuple2}")