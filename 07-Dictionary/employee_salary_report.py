n = int(input("Enter number of employees: "))
employees = {}

for i in range(n):
    name = input("Enter name: ")
    dept = input("Enter department: ")
    salary = int(input("Enter salary: "))
    employees[name] = {"dept": dept, "salary": salary}

dept_total = {}

for name in employees:
    dept = employees[name]["dept"]

    if dept in dept_total:
        dept_total[dept] += employees[name]["salary"]
    else:
        dept_total[dept] = employees[name]["salary"]

for dept in dept_total:
    print(f"{dept} = {dept_total[dept]}")