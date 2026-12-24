name = input("Enter name: ")
age = int(input("Enter age: "))
city = input("Enter city: ")

student = (name, age, city)

student_name, student_age, student_city = student

print(f"Name: {student_name}")
print(f"Age: {student_age}")
print(f"City: {student_city}")