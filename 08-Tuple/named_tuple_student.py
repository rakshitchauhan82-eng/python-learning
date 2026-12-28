from collections import namedtuple

Student = namedtuple("Student", ["name", "age", "city"])

n = int(input("Enter number of students: "))
students = []

for i in range(n):
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    city = input("Enter city: ")
    students.append(Student(name, age, city))

for s in students:
    print(f"{s.name} is {s.age} years old and lives in {s.city}")