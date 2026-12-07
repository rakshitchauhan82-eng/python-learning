numbers = list(map(int, input("Enter numbers separated by space: ").split()))
target = int(input("Enter target sum: "))

seen = set()
found = False

for i in numbers:
    if target - i in seen:
        print(f"Pair found: {target - i} and {i}")
        found = True
        break
    seen.add(i)

if not found:
    print("No pair found")