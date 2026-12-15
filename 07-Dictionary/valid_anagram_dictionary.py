str1 = input("Enter first string: ").lower()
str2 = input("Enter second string: ").lower()

if len(str1) != len(str2):
    print("Strings are not anagrams")
else:
    count = {}

    for ch in str1:
        if ch in count:
            count[ch] += 1
        else:
            count[ch] = 1

    for ch in str2:
        if ch in count:
            count[ch] -= 1
        else:
            count[ch] = -1

    is_anagram = True

    for key in count:
        if count[key] != 0:
            is_anagram = False
            break

    if is_anagram:
        print("Strings are anagrams")
    else:
        print("Strings are not anagrams")