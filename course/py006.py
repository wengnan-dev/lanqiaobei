"""
题目：利用递归函数调用方式，将所输入的5个字符，以相反顺序打印出来
解题：递归，递归算法通常与栈密切相关，其本质是 后进先出(LIFO)的过程
"""

def print_reverse(chars, idx=0):
    if idx >= len(chars):
        return
    print_reverse(chars, idx + 1)

    print(chars[idx],end="")

if __name__ == '__main__':
    data = input()
    print_reverse(data[:5])