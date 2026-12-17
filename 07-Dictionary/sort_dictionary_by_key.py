fruits = {"banana": 3, "apple": 5, "mango": 2}
keys = list(fruits.keys())

for i in range(len(keys)):
    for j in range(len(keys) - i - 1):
        if keys[j] > keys[j + 1]:
            keys[j], keys[j + 1] = keys[j + 1], keys[j]

sorted_fruits = {}

for key in keys:
    sorted_fruits[key] = fruits[key]

print(f"Sorted dictionary: {sorted_fruits}")