numbers = list(map(int, input("Enter 0, 1 and 2 separated by space: ").split()))

low = 0
mid = 0
high = len(numbers) - 1

while mid <= high:
    if numbers[mid] == 0:
        numbers[low], numbers[mid] = numbers[mid], numbers[low]
        low += 1
        mid += 1
    elif numbers[mid] == 1:
        mid += 1
    else:
        numbers[mid], numbers[high] = numbers[high], numbers[mid]
        high -= 1

print(f"Sorted list is: {numbers}")