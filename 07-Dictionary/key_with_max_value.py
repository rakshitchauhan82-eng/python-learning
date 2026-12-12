marks = {"maths": 80, "science": 95, "english": 70}

best_key = None
best_value = None

for key in marks:
    if best_value is None or marks[key] > best_value:
        best_key = key
        best_value = marks[key]

print(f"Highest marks: {best_key} = {best_value}")