import math
s, v = map(int, input().split())
arrive_time = 480
extra_time = 10
take_time = math.ceil(s / v)
start_time = arrive_time - extra_time - take_time
if start_time < 0:
    start_time += 60 * 24
h = start_time // 60
m = start_time % 60
print(f"{h:02d}:{m:02d}")

