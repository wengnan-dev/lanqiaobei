def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
a, b = map(int, input().split())
for x in [5, 7, 11]:
    if a <= x <= b:
        print(x)
for k in range(10, 10000):
    s = str(k)
    j = int(s + s[:-1][::-1])
    if j > b:
        break
    if j >= a and is_prime(j):
        print(j)