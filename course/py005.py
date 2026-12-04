"""
题目：求 1 + 2! + 3! +... + 20!的和
解题：递归/math.factorial()
"""

import math

def sum_factorial(n:int) -> int:
    total = 0
    for i in range(1, n+1):
        total += math.factorial(i)
    return total

if __name__ == '__main__':
    print(sum_factorial(20))

