n = int(input("Enter number of intervals: "))
intervals = []

for i in range(n):
    pair = list(map(int, input(f"Enter interval {i + 1} (start end): ").split()))
    intervals.append(pair)

for i in range(n):
    for j in range(n - i - 1):
        if intervals[j][0] > intervals[j + 1][0]:
            intervals[j], intervals[j + 1] = intervals[j + 1], intervals[j]

if n == 0:
    print("No intervals")
else:
    merged = [intervals[0]]

    for i in range(1, n):
        last = merged[-1]

        if intervals[i][0] <= last[1]:
            if intervals[i][1] > last[1]:
                last[1] = intervals[i][1]
        else:
            merged.append(intervals[i])

    print(f"Merged intervals: {merged}")