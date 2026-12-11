x, n = map(int, input().split())
total_distance = 0
for _ in range(n):
    if x <= 5:
        total_distance += 250
    x += 1
    if x > 7:
        x = 1
print(total_distance)
