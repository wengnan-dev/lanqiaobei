save = 0
hand = 0
for i in range(1, 13):
    cost = int(input())
    hand += 300 - cost
    if hand < 0:
        print(-i)
        break
    save += hand // 100 * 100
    hand %= 100
else:
    print(int(save*1.2) + hand)


