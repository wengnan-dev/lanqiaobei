n, k = map(int, input().split())
count_a = 0
count_b = 0
total_a = 0
total_b = 0
for i in range(1, n + 1):
    if i % k == 0:
       count_a += 1
       total_a += i
    else:
        count_b += 1
        total_b += i
average_a = total_a / count_a
average_b = total_b / count_b
print(f"{average_a:.1f} {average_b:.1f}")

