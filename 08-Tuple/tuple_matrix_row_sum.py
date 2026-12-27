rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
matrix = ()

for i in range(rows):
    row = tuple(map(int, input(f"Enter row {i + 1}: ").split()))
    matrix = matrix + (row,)

for i in range(rows):
    total = 0
    for j in range(cols):
        total += matrix[i][j]
    print(f"Row {i + 1} sum: {total}")

for j in range(cols):
    total = 0
    for i in range(rows):
        total += matrix[i][j]
    print(f"Column {j + 1} sum: {total}")