set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))

if set1.issuperset(set2):
    print("First set is a superset of the second set")
else:
    print("First set is not a superset of the second set")

if set1.isdisjoint(set2):
    print("Sets are disjoint")
else:
    print("Sets are not disjoint")