jewels = set(input("Enter jewels: "))
stones = input("Enter stones: ")
count = 0

for i in stones:
    if i in jewels:
        count += 1

print(f"Number of jewels in stones: {count}")