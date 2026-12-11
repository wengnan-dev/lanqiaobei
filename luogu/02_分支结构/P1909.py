import math
n = int(input())
total_price = []
for i in range(1, 4):
    num, price = map(int, input().split())
    pack_num = math.ceil(n / num)
    total_price.append(pack_num * price)
total_price.sort()
print(total_price[0])

