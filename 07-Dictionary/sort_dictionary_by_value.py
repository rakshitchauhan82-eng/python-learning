marks = {"maths": 80, "science": 95, "english": 70}
items = list(marks.items())

for i in range(len(items)):
    for j in range(len(items) - i - 1):
        if items[j][1] > items[j + 1][1]:
            items[j], items[j + 1] = items[j + 1], items[j]

sorted_marks = {}

for key, value in items:
    sorted_marks[key] = value

print(f"Sorted dictionary: {sorted_marks}")