a, b, c, d = map(int, input().split())
e = c - a
f = None
if d - b > 0:
    f = d - b
else:
    f = 60 - (b - d)
    e -= 1
print(f"{e} {f}")
