first = input().strip()
n = len(first)
lines = [first]
for _ in range(n - 1):
    lines.append(input().strip())
s = "".join(lines)
ans = [n]
cur = "0"
cnt = 0
for ch in s:
    if ch == cur:
        cnt += 1
    else:
        ans.append(cnt)
        cur = ch
        cnt = 1
ans.append(cnt)
print(*ans)