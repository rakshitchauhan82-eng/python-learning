original = {"a": 1, "b": 2, "c": 1, "d": 3, "e": 2}
result = {}
seen = set()

for key in original:
    if original[key] not in seen:
        result[key] = original[key]
        seen.add(original[key])

print(f"Dictionary after removing duplicate values: {result}")