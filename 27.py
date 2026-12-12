A = [[], []]

with open('27_A_28766.txt') as f:
    v = [i.split() for i in f.readlines()]
    for i in v:
        if float(i[1]) > 10:
            A[0].append([float(i[0]), float(i[1]), i[2]])
        else:
            A[1].append([float(i[0]), float(i[1]), i[2]])

B = [[], [], []]

with open('27_B_28766.txt') as f:
    v = [i.split() for i in f.readlines()]
    for i in v:
        if float(i[1]) > 24:
            B[0].append([float(i[0]), float(i[1]), i[2]])
        elif float(i[1]) > 15:
            B[1].append([float(i[0]), float(i[1]), i[2]])
        else:
            B[2].append([float(i[0]), float(i[1]), i[2]])

def dist(p1, p2):
    x1, y1, t1 = p1
    x2, y2, t2 = p2
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

def center(c):
    m = []
    for i in c:
        m.append([sum([dist(i, j) for j in c]), i])
    return min(m)[1]

from fnmatch import fnmatch
#print(len(A[0]), len(A[1])) A[0] 92 A[1] 131
c1 = center(A[0])
h = min([dist(c1, i) for i in A[0] if fnmatch(i[2], 'Y?III')])
w = max([dist(c1, i) for i in A[1] if fnmatch(i[2], 'Y?III')])
print(int(h * 10000), int(w * 10000))

s1 = center(B[0])
s2 = center(B[1])
s3 = center(B[2])
d1 = [i for i in B[0] if fnmatch(i[2], 'Z?I')]
d2 = [i for i in B[1] if fnmatch(i[2], 'Z?I')]
d3 = [i for i in B[2] if fnmatch(i[2], 'Z?I')]
e = []
for t in d1:
    for t1 in d1:
        e.append(dist(t, t1))
for t in d2:
    for t1 in d2:
        e.append(dist(t, t1))
for t in d3:
    for t1 in d3:
        e.append(dist(t, t1))
g = min(filter(lambda x: x != 0.0, e))


f1 = len([dist(s1, i) for i in B[0] if fnmatch(i[2], 'Z?I')])  # 3
f2 = len([dist(s2, i) for i in B[1] if fnmatch(i[2], 'Z?I')])  # 1
f3 = len([dist(s3, i) for i in B[2] if fnmatch(i[2], 'Z?I')])  # 9
k = dist(s2, s3)
print(int(g * 10000), int(k * 10000))