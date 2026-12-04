"""
题目：编写一个程序，查找所有此类数字，它们可以被7整除，
     但不能是5的倍数（在2000和3200之间（均包括在内））
"""
list = []
for i in range(2000, 3201):
    if(i % 7 == 0) and (i % 5 != 0):
        list.append(str(i))

print(list)

"""
range(start, stop, step)
- start: 计算从 start 开始。默认是从 0 开始。
  例如range(5)等价于 range(0,5)
- stop: 计数到 stop 结束，但不包括 stop 。例如：
  range(0, 5) 是[0, 1, 2, 3, 4] 没有5
- step：步长，默认为1。例如：range(0, 5) 等价于
  range(0, 5, 1)
"""