student = {"name": "Rahul", "age": 20, "city": "Delhi"}
key = input("Enter key to check: ")

if key in student:
    print(f"{key} is present in the dictionary")
else:
    print(f"{key} is not present in the dictionary")