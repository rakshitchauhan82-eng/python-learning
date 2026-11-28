numbers = list(map(int, input("Enter numbers separated by space: ").split()))
target = int(input("Enter target sum: "))
found = False

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print(f"Indices are: {i} and {j}")
            found = True
            break
    if found:
        break

if not found:
    print("No pair found")