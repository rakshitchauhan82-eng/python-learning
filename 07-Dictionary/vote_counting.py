n = int(input("Enter number of votes: "))
votes = {}

for i in range(n):
    name = input("Enter candidate name: ")

    if name in votes:
        votes[name] += 1
    else:
        votes[name] = 1

winner = None
best = 0

for name in votes:
    print(f"{name} = {votes[name]}")

    if votes[name] > best:
        best = votes[name]
        winner = name

print(f"Winner is: {winner}")