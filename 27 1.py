A = [[], [], [], []]

with open('27 (2).txt') as f:
    v = f.readlines()
    for i in v:
        b = i.replace(',', '.').split()
        if float(b[0]) > 0:
            A[0].append([float(b[0]), float(b[1]), b[2]])
        elif float(b[1]) > 40:
            A[1].append([float(b[0]), float(b[1]), b[2]])
        elif float(b[1]) > -40:
            A[2].append([float(b[0]), float(b[1]), b[2]])
        else:
            A[3].append([float(b[0]), float(b[1]), b[2]])

def dist(t1, t2):
    x1, y1, m1 = t1
    x2, y2, m2 = t2
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

def center(c):
    m = []
    for i in c:
        m.append([sum(dist(i, j) for j in c), i])
    return min(m)[1]

q = []
w = []
s = [center(A[0]), center(A[1]), center(A[2]), center(A[3])]
for i in range(4):
    q += [dist(t, r) for t in A[i] for r in A[i] if t[2] == 'II' and r[2] == 'II']
    w += [dist(s[i], k) for k in A[i]]
print(max(q) * 10000, max(w) * 10000)

    