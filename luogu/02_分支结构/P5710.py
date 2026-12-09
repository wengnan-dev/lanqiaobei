x = int(input())
c1 = (x % 2  == 0)
c2 = (4 < x <= 12)
A = 1 if (c1 and c2) else 0
Uim = 1 if (c1 or c2) else 0
B = 1 if (c1 != c2) else 0
Z = 1 if (not c1 and not c2) else 0
print(f"{A} {Uim} {B} {Z}")