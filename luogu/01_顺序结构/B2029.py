import math
h, r = map(int, input().split())
water = 20 * 10 ** 3
pi = 3.14
V = pi * r ** 2 * h
res = math.ceil(water / V)
print(res)