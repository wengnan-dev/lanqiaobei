n = int(input())
grid = [[0] * n for _ in range(n)]
dr = [0, 1, 0, -1]
dc = [1, 0, -1, 0]
r, c = 0, 0
d = 0
for num in range(1, n * n + 1):
    grid[r][c] = num
    nr = r + dr[d]
    nc = c + dc[d]
    if nr < 0 or nr >=n or nc < 0 or nc >= n or grid[nr][nc] != 0:
        d = (d + 1) % 4
        nr = r + dr[d]
        nc = c + dc[d]
    r, c = nr, nc
for row in grid:
    for x in row:
        print(f"{x:3d}", end="")
    print()