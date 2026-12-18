n = int(input("Enter number of students: "))
grades = {"A": 0, "B": 0, "C": 0, "F": 0}

for i in range(n):
    marks = int(input("Enter marks: "))

    if marks >= 90:
        grades["A"] += 1
    elif marks >= 75:
        grades["B"] += 1
    elif marks >= 50:
        grades["C"] += 1
    else:
        grades["F"] += 1

for grade in grades:
    print(f"{grade} = {grades[grade]}")