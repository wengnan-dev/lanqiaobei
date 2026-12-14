s = input().replace("-", "")
total = 0
for i in range(9):
    total += int(s[i]) * (i + 1)
mod = total % 11
if mod == 10:
    check = "X"
else:
    check = str(mod)
if check == s[9]:
    print("Right")
else:
    print(f"{s[0]}-{s[1:4]}-{s[4:9]}-{check}")