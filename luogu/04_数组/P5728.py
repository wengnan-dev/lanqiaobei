n = int(input())
students = []
for _ in range(n):
    c, m, e = map(int, input().split())
    students.append((c, m, e, c + m + e))
cnt = 0
for i in range(n):
    for j in range(i + 1, n):
        c1, m1, e1, t1 = students[i]
        c2, m2, e2, t2 = students[j]
        if (abs(c1 - c2) <= 5 and
            abs(m1 - m2) <= 5 and
            abs(e1 - e2) <= 5 and
            abs(t1 - t2) <= 10):
            cnt += 1
print(cnt)

