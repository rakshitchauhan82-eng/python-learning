tuples = [(1, 2), (), (3,), (), (4, 5, 6)]
result = []

for t in tuples:
    if len(t) > 0:
        result.append(t)

print(f"List after removing empty tuples: {result}")