n = int(input("Enter number of students: "))
students = {}

for i in range(n):
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    city = input("Enter city: ")
    students[name] = {"age": age, "city": city}

for name in students:
    print(f"{name}: age = {students[name]['age']}, city = {students[name]['city']}")