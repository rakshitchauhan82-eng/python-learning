dict1 = {"a": 1, "b": 2, "c": 3}
dict2 = {"b": 2, "c": 4, "d": 5}
common = {}

for key in dict1:
    if key in dict2 and dict1[key] == dict2[key]:
        common[key] = dict1[key]

print(f"Common items: {common}")