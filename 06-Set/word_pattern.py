pattern = input("Enter pattern: ")
words = input("Enter sentence: ").split()

if len(pattern) != len(words):
    print("Sentence does not follow the pattern")
else:
    pairs = set(zip(pattern, words))

    if len(pairs) == len(set(pattern)) == len(set(words)):
        print("Sentence follows the pattern")
    else:
        print("Sentence does not follow the pattern")