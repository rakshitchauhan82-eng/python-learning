n = int(input("Enter number of students: "))
students = {}

for i in range(n):
    name = input("Enter name: ")
    marks = list(map(int, input("Enter marks separated by space: ").split()))
    students[name] = marks

best_name = None
best_avg = None

for name in students:
    total = 0

    for m in students[name]:
        total += m

    avg = total / len(students[name])

    if best_avg is None or avg > best_avg:
        best_name = name
        best_avg = avg

print(f"Top student: {best_name}")
print(f"Average marks: {best_avg}")