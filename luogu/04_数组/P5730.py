n = int(input())
s = input().strip()
digits = [
    ["XXX", "X.X", "X.X", "X.X", "XXX"],
    ["..X", "..X", "..X", "..X", "..X"],
    ["XXX", "..X", "XXX", "X..", "XXX"],
    ["XXX", "..X", "XXX", "..X", "XXX"],
    ["X.X", "X.X", "XXX", "..X", "..X"],
    ["XXX", "X..", "XXX", "..X", "XXX"],
    ["XXX", "X..", "XXX", "X.X", "XXX"],
    ["XXX", "..X", "..X", "..X", "..X"],
    ["XXX", "X.X", "XXX", "X.X", "XXX"],
    ["XXX", "X.X", "XXX", "..X", "XXX"],
]
for r in range(5):
    row_parts = []
    for ch in s:
        d = int(ch)
        row_parts.append(digits[d][r])
    print(".".join(row_parts))