numbers = list(map(int, input("Enter positive numbers separated by space: ").split()))
target = int(input("Enter target sum: "))

start = 0
current = 0
found = False

for end in range(len(numbers)):
    current += numbers[end]

    while current > target and start < end:
        current -= numbers[start]
        start += 1

    if current == target:
        print(f"Subarray found from index {start} to {end}")
        found = True
        break

if not found:
    print("No subarray found")