import math
sides = list(map(int, input().split()))
sides.sort()
short_side = sides[0]
hypotenuse = sides[2]
g = math.gcd(hypotenuse, short_side)
print(f"{short_side // g}/{hypotenuse // g}")
