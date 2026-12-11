sides = list(map(int, input().split()))
sides.sort()
a, b, c = sides
ab_sum = a**2 + b**2
c_square = c**2
if a + b <= c:
    print("Not triangle")
else:
    if ab_sum == c_square:
        print("Right triangle")
    elif ab_sum > c_square:
        print("Acute triangle")
    elif ab_sum < c_square:
        print("Obtuse triangle")
    if a == b or b == c:
        print("Isosceles triangle")
    if a == b == c:
        print("Equilateral triangle")


