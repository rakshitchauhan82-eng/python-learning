n = int(input("Enter number of subjects: "))
marks = {}

for i in range(n):
    subject = input("Enter subject: ")
    marks[subject] = int(input("Enter marks: "))

total = 0

for key in marks:
    total += marks[key]

print(f"Total marks: {total}")

if n > 0:
    print(f"Average marks: {total / n}")