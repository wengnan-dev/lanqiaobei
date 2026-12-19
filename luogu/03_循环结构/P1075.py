n = int(input())
min_prime = 0
max_prime = 0
for i in range(2, int(n**0.5)+1):
    if n % i == 0:
        min_prime = i
        max_prime = n / i
print(int(max_prime))