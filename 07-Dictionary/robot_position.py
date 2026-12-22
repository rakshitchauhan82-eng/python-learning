moves = input("Enter moves (U, D, L, R): ").upper()

direction = {"U": (0, 1), "D": (0, -1), "L": (-1, 0), "R": (1, 0)}

x = 0
y = 0

for m in moves:
    if m in direction:
        x += direction[m][0]
        y += direction[m][1]

print(f"Final position: ({x}, {y})")

if x == 0 and y == 0:
    print("Robot returned to the start")
else:
    print("Robot did not return to the start")