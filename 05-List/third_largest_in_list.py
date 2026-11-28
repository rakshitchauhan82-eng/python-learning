numbers = list(map(int, input("Enter numbers separated by space: ").split()))

first = None
second = None
third = None

for i in numbers:
    if i == first or i == second or i == third:
        continue

    if first is None or i > first:
        third = second
        second = first
        first = i
    elif second is None or i > second:
        third = second
        second = i
    elif third is None or i > third:
        third = i

if third is None:
    print("Third largest number does not exist")
else:
    print(f"Third largest number is: {third}")