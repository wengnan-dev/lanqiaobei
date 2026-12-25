n = int(input())
a = list(map(int, input().split()))
sums = []
for i in range(n):
    for j in range(i+1, n):
        possible_sum = a[i] + a[j]
        if possible_sum not in sums:
            sums.append(possible_sum)
ans = 0
for x in a:
    if x in sums:
        ans += 1
print(ans)