numbers = list(map(int, input("Enter numbers separated by space: ").split()))

left = 0
right = len(numbers) - 1

while left < right:
    numbers[left], numbers[right] = numbers[right], numbers[left]
    left += 1
    right -= 1

print(f"Reversed list is: {numbers}")