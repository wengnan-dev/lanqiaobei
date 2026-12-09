import math

def main():
    t = int(input())
    if t == 1:
        print("I love Luogu!")

    elif t == 2:
        total = 10
        A = 2
        Uim = 4
        B = total - A - Uim
        print(f"{A + Uim} {B}")

    elif t == 3:
        total = 14
        people = 4
        print(total // people)
        print(total // people * people)
        print(total % people)

    elif t == 4:
        total = 500
        people = 3
        print(f"{total / people:.6g}")

    elif t == 5:
        train_1 = 260
        v1 = 12
        train_2 = 220
        v2 = 20
        t = (train_1 + train_2) // (v1 + v2)
        print(t)

    elif t == 6:
        length = 9
        width = 6
        result = math.sqrt(6**2 + 9**2)
        print(f"{result:.6g}")

    elif t == 7:
        account = 100
        account += 10
        print(account)
        account -= 20
        print(account)
        account = 0
        print(account)

    elif t == 8:
        r = 5
        pi = 3.141593
        print(f"{2 * pi * r:.6g}")
        print(f"{pi * r ** 2:.6g}")
        print(f"{(4 / 3 * pi * r ** 3):.6g}")

    elif t == 9:
        print(f"{(1 + 7 / 4) * 8:.6g}")

    elif t == 10:
        print(9)

    elif t == 11:
        A_speed = 5
        B_speed = 8
        distance = 100
        print(f"{distance / (B_speed - A_speed):.6g}")

    elif t == 12:
        print(13)
        print("R")

    elif t == 13:
        pi = 3.141593
        r1 = 4
        r2 = 10
        V1 = (4 / 3) * pi * r1 ** 3
        V2 = (4 / 3) * pi * r2 ** 3
        V = V1 + V2
        print(int(V ** (1 / 3)))

    elif t == 14:
        print(50)

if __name__ == '__main__':
    main()






