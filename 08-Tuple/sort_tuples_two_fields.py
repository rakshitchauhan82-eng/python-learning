n = int(input("Enter number of students: "))
students = []

for i in range(n):
    name = input("Enter name: ")
    marks = int(input("Enter marks: "))
    students.append((name, marks))

for i in range(len(students)):
    for j in range(len(students) - i - 1):
        a = students[j]
        b = students[j + 1]

        if a[1] < b[1] or (a[1] == b[1] and a[0] > b[0]):
            students[j], students[j + 1] = students[j + 1], students[j]

print(f"Sorted students: {students}")