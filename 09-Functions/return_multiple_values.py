def calculate(a, b):
    return a + b, a - b, a * b

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

total, difference, product = calculate(num1, num2)

print(f"Sum: {total}")
print(f"Difference: {difference}")
print(f"Product: {product}")