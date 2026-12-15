N = int(input())
if N > 0:
    if N % 10 == 0:
        print(int(str(N)[-2::-1]))
    else:
        print(int(str(N)[::-1]))
elif N < 0:
    if N % 10 == 0:
        print(int("-" + str(N)[-2:0:-1]))
    else:
        print(int("-" + str(N)[:0:-1]))
else:
    print(0)