dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}
merged = {}

for key in dict1:
    merged[key] = dict1[key]

for key in dict2:
    merged[key] = dict2[key]

print(f"Merged dictionary: {merged}")