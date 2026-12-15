def is_prime(n):
    if n < 2:
        return False
    else:
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True
L = int(input())
cnt = 0
packet = 0
num = 0
while True:
    if is_prime(num):
        if packet + num > L:
            break
        print(num)
        cnt += 1
        packet += num
    num += 1
print(cnt)
