str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

common = set(str1) & set(str2)

print(f"Common characters: {sorted(common)}")
print(f"Count: {len(common)}")