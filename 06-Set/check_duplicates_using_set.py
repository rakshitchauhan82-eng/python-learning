numbers = list(map(int, input("Enter numbers separated by space: ").split()))

if len(numbers) != len(set(numbers)):
    print("List contains duplicates")
else:
    print("List does not contain duplicates")