n = int(input())
lights = [0] * 2000005
for _ in range(n):
    a_str, t_str = input().split()
    t = int(t_str)
    A = int(a_str.replace(".", ""))
    for i in range(1, t + 1):
        pos = (i * A) // 1000000
        lights[pos] ^= 1
print(lights.index(1))

