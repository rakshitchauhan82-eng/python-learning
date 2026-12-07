n = int(input("Enter a number: "))
original = n
seen = set()

while n != 1 and n not in seen:
    seen.add(n)
    total = 0

    for digit in str(n):
        total += int(digit) ** 2

    n = total

if n == 1:
    print(f"{original} is a happy number")
else:
    print(f"{original} is not a happy number")