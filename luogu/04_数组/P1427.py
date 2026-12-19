lst = list(map(int, input().split()))
new_lst = lst[:-1][::-1]
print(" ".join(map(str, new_lst)))