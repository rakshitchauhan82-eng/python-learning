student = {"name": "Rahul", "age": 20, "city": "Delhi"}
key = input("Enter key: ")

value = student.get(key, "Key not found")

print(f"Value is: {value}")