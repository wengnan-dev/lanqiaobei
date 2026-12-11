max_upset = 8
max_day = 0
for i in range(1, 8):
    school_time, extra_time = map(int, input().split())
    total_time = school_time + extra_time
    if total_time > 8 and total_time > max_upset:
        max_upset = total_time
        max_day = i
print(max_day)