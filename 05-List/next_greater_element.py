numbers = list(map(int, input("Enter numbers separated by space: ").split()))
result = []

for i in range(len(numbers)):
    next_greater = -1

    for j in range(i + 1, len(numbers)):
        if numbers[j] > numbers[i]:
            next_greater = numbers[j]
            break

    result.append(next_greater)

print(f"Next greater elements: {result}")