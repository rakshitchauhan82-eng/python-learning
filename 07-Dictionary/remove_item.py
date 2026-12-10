student = {"name": "Rahul", "age": 20, "city": "Delhi"}
key = input("Enter key to remove: ")

if key in student:
    del student[key]
    print(f"Dictionary after removing: {student}")
else:
    print(f"{key} is not present in the dictionary")