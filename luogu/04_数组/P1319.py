nums = list(map(int, input().split()))
n = nums[0]
s = ''
for i, cnt in enumerate(nums[1:]):
    if i % 2 == 0:
        s += '0' * cnt
    else:
        s += "1" * cnt
for i in range(0, n * n, n):
    print(s[i:i+n])
