n = int(input("Enter number of places: "))
places = {}

for i in range(n):
    x = int(input("Enter x: "))
    y = int(input("Enter y: "))
    name = input("Enter place name: ")
    places[(x, y)] = name

sx = int(input("Enter x to search: "))
sy = int(input("Enter y to search: "))

if (sx, sy) in places:
    print(f"Place at ({sx}, {sy}): {places[(sx, sy)]}")
else:
    print(f"No place found at ({sx}, {sy})")