n = 4
grid = []

for i in range(n):
    row = list(map(int, input(f"Enter row {i + 1}: ").split()))
    grid.append(row)

valid = True

for i in range(n):
    row_seen = set()
    col_seen = set()

    for j in range(n):
        if grid[i][j] != 0:
            if grid[i][j] in row_seen:
                valid = False
            row_seen.add(grid[i][j])

        if grid[j][i] != 0:
            if grid[j][i] in col_seen:
                valid = False
            col_seen.add(grid[j][i])

if valid:
    print("Grid is valid")
else:
    print("Grid is not valid")