numbers = tuple(map(int, input("Enter numbers separated by space: ").split()))
temp = list(numbers)

for i in range(len(temp)):
    for j in range(len(temp) - i - 1):
        if temp[j] > temp[j + 1]:
            temp[j], temp[j + 1] = temp[j + 1], temp[j]

print(f"Sorted tuple: {tuple(temp)}")
