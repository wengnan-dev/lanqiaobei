n, m = map(int, input().split())
a = [int(input()) for _ in range(n)]
window_sum = sum(a[:m])
ans = window_sum
for i in range(m, n-1):
    window_sum += a[i] - a[i - m]
    if window_sum < ans:
        ans = window_sum
print(ans)