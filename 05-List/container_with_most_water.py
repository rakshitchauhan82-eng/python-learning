heights = list(map(int, input("Enter heights separated by space: ").split()))

left = 0
right = len(heights) - 1
best = 0

while left < right:
    if heights[left] < heights[right]:
        height = heights[left]
    else:
        height = heights[right]

    area = height * (right - left)

    if area > best:
        best = area

    if heights[left] < heights[right]:
        left += 1
    else:
        right -= 1

print(f"Maximum water: {best}")