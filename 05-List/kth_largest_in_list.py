numbers = list(map(int, input("Enter numbers separated by space: ").split()))
k = int(input("Enter k: "))

if k < 1 or k > len(numbers):
    print("Invalid k")
else:
    for i in range(k):
        max_index = i

        for j in range(i + 1, len(numbers)):
            if numbers[j] > numbers[max_index]:
                max_index = j

        numbers[i], numbers[max_index] = numbers[max_index], numbers[i]

    print(f"{k}th largest number is: {numbers[k - 1]}")