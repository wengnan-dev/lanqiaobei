n, m, k = map(int, input().split())
grid = [[0] * n for _ in range(n)]
for _ in range(m):
    x, y = map(int, input().split())
    x -= 1
    y -= 1
    for dx in range(-2, 3):
        for dy in range(-2, 3):
            if abs(dx) + abs(dy) <= 2:
                nx = x + dx
                ny = y + dy
                if 0 <= nx < n and 0 <= ny < n:
                    grid[nx][ny] = 1
for _ in range(k):
    x, y = map(int, input().split())
    x -= 1
    y -= 1
    for dx in range(-2, 3):
        for dy in range(-2, 3):
            nx = x + dx
            ny = y + dy
            if 0 <= nx < n and 0 <= ny < n:
                grid[nx][ny] = 1
ans = 0
for r in range(n):
    for c in range(n):
        if grid[r][c] == 0:
            ans += 1
print(ans)