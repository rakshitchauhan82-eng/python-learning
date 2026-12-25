n = int(input("Enter number of students: "))
students = ()

for i in range(n):
    name = input("Enter name: ")
    marks = int(input("Enter marks: "))
    students = students + ((name, marks),)

for name, marks in students:
    print(f"{name} scored {marks}")