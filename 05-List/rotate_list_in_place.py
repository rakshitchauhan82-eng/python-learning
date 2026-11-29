numbers = list(map(int, input("Enter numbers separated by space: ").split()))
k = int(input("Enter number of positions: "))

n = len(numbers)

if n == 0:
    print("List is empty")
else:
    k = k % n

    def reverse(left, right):
        while left < right:
            numbers[left], numbers[right] = numbers[right], numbers[left]
            left += 1
            right -= 1

    reverse(0, n - 1)
    reverse(0, k - 1)
    reverse(k, n - 1)

    print(f"List after rotating: {numbers}")