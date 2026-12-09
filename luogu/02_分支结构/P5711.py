n = int(input())
normal = (n % 4 == 0 and n % 100 != 0)
century = (n % 400 == 0)
res = 1 if (normal or century) else 0
print(res)