n = int(input("Enter number of points: "))
points = []

for i in range(n):
    x = int(input("Enter x: "))
    y = int(input("Enter y: "))
    points.append((x, y))

if len(points) == 0:
    print("No points")
else:
    closest = points[0]
    best = closest[0] ** 2 + closest[1] ** 2

    for p in points:
        dist = p[0] ** 2 + p[1] ** 2

        if dist < best:
            best = dist
            closest = p

    print(f"Closest point: {closest}")