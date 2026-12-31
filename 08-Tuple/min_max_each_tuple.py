tuples = [(3, 1, 4), (9, 2), (5,)]

for t in tuples:
    smallest = t[0]
    largest = t[0]

    for item in t:
        if item < smallest:
            smallest = item
        if item > largest:
            largest = item

    print(f"{t}: min = {smallest}, max = {largest}")