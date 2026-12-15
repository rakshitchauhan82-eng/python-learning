numbers = list(map(int, input("Enter numbers separated by space: ").split()))
target = int(input("Enter target sum: "))

seen = {}
found = False

for i in range(len(numbers)):
    need = target - numbers[i]

    if need in seen:
        print(f"Indices are: {seen[need]} and {i}")
        found = True
        break

    seen[numbers[i]] = i

if not found:
    print("No pair found")