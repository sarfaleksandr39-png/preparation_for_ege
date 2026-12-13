A = [[], [], []]

with open('27 (1).txt') as f:
    v = [i for i in f.readlines()]
    for i in v:
        b = i.replace(',', '.').split()
        e = 0.5 * float(b[4]) * (float(b[2]) ** 2 + float(b[3]) ** 2)
        if e > 125:
            A[0].append([float(b[0]), float(b[1]), e, b[5]])
        elif e > 75:
            A[1].append([float(b[0]), float(b[1]), e, b[5]])
        else:
            A[2].append([float(b[0]), float(b[1]), e, b[5]])

def dist(t, t1):
    x1, y1, e1, m1 = t
    x2, y2, e2, m2 = t1
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

def center(c):
    m = []
    for i in c:
        m.append([sum(abs(i[2] - j[2]) for j in c), i])
    return min(m)[1]

s1 = [dist(i, j) for i in A[0] for j in A[0] if i[3] == 'V' and j[3] == 'V']
s2 = [dist(i, j) for i in A[1] for j in A[1] if i[3] == 'V' and j[3] == 'V']
s3 = [dist(i, j) for i in A[2] for j in A[2] if i[3] == 'V' and j[3] == 'V']
print(int(max(s1 + s2 + s3) * 10000))
print(int(min(center(A[0])[2], center(A[1])[2], center(A[2])[2]) * 10000))