numbers = list(map(int, input("Enter numbers separated by space: ").split()))
k = int(input("Enter k: "))

prefix_count = {0: 1}
current = 0
count = 0

for i in numbers:
    current += i

    if current - k in prefix_count:
        count += prefix_count[current - k]

    if current in prefix_count:
        prefix_count[current] += 1
    else:
        prefix_count[current] = 1

print(f"Number of subarrays: {count}")