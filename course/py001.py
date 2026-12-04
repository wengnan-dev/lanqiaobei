"""
题目：有 1、2、3、4 个数字，能组成多少个互不相同且无重复数字的三位数？都是多少？
整体逻辑：遍历1-4并且把所有符合条件的排列组合放到集合中，并且确保百位、十位、个位不能重复
"""

digits = [1, 2, 3, 4]
nums = []

for a in digits: # 百位
    for b in digits: # 十位
        if a == b:
            continue
        for c in digits: # 个位
            if c == a or c == b:
                continue

            nums.append(100 * a + 10 * b + c)

print(f"共有{len(nums)}个三位数")
print(nums)