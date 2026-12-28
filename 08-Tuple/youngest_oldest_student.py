n = int(input("Enter number of students: "))
students = []

for i in range(n):
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    students.append((name, age))

if len(students) == 0:
    print("No students")
else:
    youngest = students[0]
    oldest = students[0]

    for s in students:
        if s[1] < youngest[1]:
            youngest = s
        if s[1] > oldest[1]:
            oldest = s

    print(f"Youngest: {youngest[0]} ({youngest[1]})")
    print(f"Oldest: {oldest[0]} ({oldest[1]})")