n = int(input())
vary = [n]
while n != 1:
    if n % 2 != 0:
        n = n * 3 + 1
        vary.append(n)
    else:
        n //= 2
        vary.append(n)
ans = vary[::-1]
print(" ".join(map(str, ans)))