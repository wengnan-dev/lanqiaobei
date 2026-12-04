"""
题目：输入三个整数 x, y, z，请把这三个数由小到大输出
解题：排序实现（sorted)
"""

# 输入三个数
x = int(input("请输入第一个整数 x:"))
y = int(input("请输入第二个整数 y:"))
z = int(input("请输入第三个整数 z:"))

# 将三个整数进行排序
numbers = [x, y, z]
sorted_numbers = sorted(numbers)

# 输入结果
print(f"从小到大：{sorted_numbers[0]}, {sorted_numbers[1]}, {sorted_numbers[2]}")