str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

if len(str1) != len(str2):
    print("Strings are not isomorphic")
else:
    pairs = set(zip(str1, str2))

    if len(pairs) == len(set(str1)) == len(set(str2)):
        print("Strings are isomorphic")
    else:
        print("Strings are not isomorphic")