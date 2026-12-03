set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))

intersection = set1 & set2

print(f"Intersection is: {intersection}")