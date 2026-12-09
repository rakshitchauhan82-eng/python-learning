str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

for i in set(str2):
    if str2.count(i) > str1.count(i):
        print(f"Extra letter is: {i}")
        break