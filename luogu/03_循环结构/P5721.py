n = int(input())
num = 1
for i in range(n):
    for j in range(n - i):
        print(f"{num:02d}", end="")
        num += 1
    print()
