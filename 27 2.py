A = [[], [], []]

from math import cos, sin, pi
with open('27 (5).txt') as f:
    v = f.readlines()
    for i in v:
        b = i.replace(',', '.').strip().split()
        if float(b[0]) < 40:
            A[0].append([float(b[1]) * cos((pi * float(b[0])) / 180), float(b[1]) * sin((pi * float(b[0])) / 180), b[2]])
        elif float(b[0]) < 80:
            A[1].append([float(b[1]) * cos((pi * float(b[0])) / 180), float(b[1]) * sin((pi * float(b[0])) / 180), b[2]])
        else:
            A[2].append([float(b[1]) * cos((pi * float(b[0])) / 180), float(b[1]) * sin((pi * float(b[0])) / 180), b[2]])

def dist(t1, t2):
    x1, y1, m1 = t1
    x2, y2, m2 = t2
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

def center(c):
    m = []
    for i in c:
        m.append([sum(dist(i, j) for j in c), i])
    return min(m)[1]

s = [center(A[0]), center(A[1]), center(A[2])]
s1 = max(dist(s[0], j) for j in A[0] if j[2] == 'G')
s2 = max(dist(s[1], j) for j in A[1] if j[2] == 'G')
s3 = max(dist(s[2], j) for j in A[2] if j[2] == 'G')
print(int(max(s1, s2, s3) * 10000))
print(int(max(dist([0, 0, ''], s[0]), dist([0, 0, ''], s[1]), dist([0, 0, ''], s[2])) * 10000))


