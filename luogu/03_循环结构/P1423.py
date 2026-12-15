s = float(input())
distance = 0
step = 0
length = 2
while distance < s:
    distance += length
    step += 1
    length *= 0.98
print(step)