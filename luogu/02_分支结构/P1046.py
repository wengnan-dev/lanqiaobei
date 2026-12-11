pick_num = 0
apples = list(map(int, input().split()))
hand_max_height = int(input())
max_height = hand_max_height + 30
for i in apples:
    if i <= max_height:
        pick_num += 1
print(pick_num)
