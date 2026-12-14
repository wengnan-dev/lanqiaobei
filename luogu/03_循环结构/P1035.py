k = int(input())
S = 0
num = 1
while S <= k:
    S += 1 / num
    num += 1
print(num - 1)