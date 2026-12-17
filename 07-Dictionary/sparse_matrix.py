rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
sparse = {}

for i in range(rows):
    row = list(map(int, input(f"Enter row {i + 1}: ").split()))

    for j in range(cols):
        if row[j] != 0:
            sparse[(i, j)] = row[j]

print(f"Non-zero elements: {sparse}")