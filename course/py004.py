"""
题目：输入一行字符，分别统计出其中英文字母、空格、数字和其他字符的个数
"""
def main():
    text = input("请输入一行字符：")
    # 字母统计
    letter_count = sum(1 for ch in text if ch.isalpha())
    # 空格统计
    space_count = sum(1 for ch in text if ch.isspace())
    # 数字统计
    digit_count = sum(1 for ch in text if ch.isdigit())
    # 其他统计
    other_count = len(text) - letter_count - space_count - digit_count

    print(f"字母数量：{letter_count}")
    print(f"空格数量：{space_count}")
    print(f"数字数量：{digit_count}")
    print(f"其他数量：{other_count}")



if __name__ == '__main__':
    main()