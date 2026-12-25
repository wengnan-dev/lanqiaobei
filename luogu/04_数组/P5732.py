n = int(input())
tri = [[0] * n for _ in range(n)]
for i in range(n):
    for j in range(i + 1):
        if j == 0 or j == i:
            tri[i][j] = 1
        else:
            tri[i][j] = tri[i - 1][j - 1] + tri[i - 1][j]
for i in range(n):
    print(*tri[i][:i + 1])