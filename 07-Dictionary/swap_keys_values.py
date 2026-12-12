original = {"a": 1, "b": 2, "c": 3}
swapped = {}

for key in original:
    swapped[original[key]] = key

print(f"Swapped dictionary: {swapped}")