m, t, s = map(int, input().split())
if t == 0:
    print(0)
else:
    if s % t == 0:
        eaten = s // t
    else:
        eaten = s // t + 1

    remain = m - eaten
    if remain < 0:
        print(0)
    else:
        print(remain)
