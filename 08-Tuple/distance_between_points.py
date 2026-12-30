x1 = int(input("Enter x of first point: "))
y1 = int(input("Enter y of first point: "))
x2 = int(input("Enter x of second point: "))
y2 = int(input("Enter y of second point: "))

p1 = (x1, y1)
p2 = (x2, y2)

distance = ((p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2) ** 0.5

print(f"Distance between the points: {distance}")