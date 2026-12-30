n = int(input("Enter size of the square matrix: "))
matrix = ()

for i in range(n):
    row = tuple(map(int, input(f"Enter row {i + 1}: ").split()))
    matrix = matrix + (row,)

rotated = ()

for j in range(n):
    new_row = ()

    for i in range(n - 1, -1, -1):
        new_row = new_row + (matrix[i][j],)

    rotated = rotated + (new_row,)

print("Rotated matrix:")

for row in rotated:
    print(row)