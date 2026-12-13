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

def dist1(t1, t2):
    x1, y1, m1 = t1
    x2, y2, m2 = t2
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2)

def center(c):
    m = []
    for i in c[:len(c) // 2 + 1]:
        m.append([sum(dist1(i, j) for j in c), i])
    return min(m)[1]

q = []
w = []
for i in range(4):
    q += [dist(t, r) for t in A[i] for r in A[i] if t[2] == 'II' and r[2] == 'II']
    w += [dist(center(A[i]), k) for k in A[i]]
print(max(q) * 10000, max(w) * 10000)


'https://education.yandex.ru/ege/inf/task/35f6bf16-96c0-4402-9d69-00877320b41f'
    