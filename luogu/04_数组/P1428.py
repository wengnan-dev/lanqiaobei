n = int(input())
a = list(map(int, input().split()))
ans = [sum(1 for j in a[:i] if a[i] > j) for i in range(n)]
print(" ".join(map(str, ans)))
