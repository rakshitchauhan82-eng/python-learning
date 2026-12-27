nested = ((1, 2), (3, 4), (5,))
flat = ()

for inner in nested:
    for item in inner:
        flat = flat + (item,)

print(f"Flattened tuple: {flat}")