n = int(input())
grid = [[0] * n for _ in range(n)]
r, c = 0, n // 2
grid[r][c] = 1
for k in range(2, n * n + 1):
    if r == 0 and c != n - 1:
        r = n - 1
        c += 1
    elif c == n - 1 and r != 0:
        r -= 1
        c = 0
    elif r == 0 and c == n - 1:
        r += 1
    else:
        if grid[r-1][c+1] == 0:
            r -= 1
            c += 1
        else:
            r += 1
    grid[r][c] = k
for row in grid:
    print(*row)