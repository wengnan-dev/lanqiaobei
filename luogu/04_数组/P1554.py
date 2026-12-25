m, n = map(int, input().split())
cnt = [0] * 10
for i in range(m, n+1):
    for ch in str(i):
        cnt[int(ch)] += 1
print(*cnt)