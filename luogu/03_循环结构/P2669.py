k = int(input())
total = 0
coin = 1
remain = 1
day = 0
while day < k:
    day += 1
    total += coin
    remain -= 1
    if remain == 0:
        coin += 1
        remain = coin
print(total)