N = int(input())
M = N // 364
for x in range(min(M - 3, 100), 0, -1):
    if (M - x) % 3 == 0:
        k = (M - x) // 3
        if k > 0:
            print(x)
            print(k)
            break