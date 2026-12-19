n = int(input())
num = 1
for i in range(n):
    for _ in range(n):
        print(f"{num:02d}", end="")
        num += 1
    print()

print()

num = 1
for i in range(n):
    print("  " * (n - i - 1), end="")
    for j in range(i + 1):
        print(f"{num:02d}", end="")
        num += 1
    print()