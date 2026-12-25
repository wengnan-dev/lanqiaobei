n = int(input())
award_num = list(map(int, input().split()))
cnt = 0
award = []
for _ in range(n):
    buy_num = list(map(int, input().split()))
    for i in buy_num:
        if i in award_num:
            cnt += 1
    award.append(cnt)
    cnt = 0
ans = []
for i in range(7, 0, -1):
    ans.append(award.count(i))
print(" ".join(map(str, ans)))
