A = [[], [], [], []]

with open('27 (8).txt') as f:
    v = f.readlines()
    for i in v:
        b = i.replace(',', '.').strip().split()
        e = 0.5 * float(b[4]) * (float(b[2]) ** 2 + float(b[3]) ** 2)
        if e > 18:
            A[0].append([float(b[0]), float(b[1]), e, b[5]])
        elif e > 13:
            A[1].append([float(b[0]), float(b[1]), e, b[5]])
        elif e > 8:
            A[2].append([float(b[0]), float(b[1]), e, b[5]])
        else:
            A[3].append([float(b[0]), float(b[1]), e, b[5]])

def dist(t1, t2):
    x1, y1, e1, m1 = t1
    x2, y2, e2, m2 = t2
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

def center(c):
    m = []
    for i in c:
        m.append([sum(abs(i[2] - j[2]) for j in c), i])
    return sorted(m, key=lambda x: (x[0], -x[1][2]))[0][1]

s = [center(A[0]), center(A[1]), center(A[2]), center(A[3])]
print(int(min([dist(i, j) for i in s for j in s if i != j]) * 10000))
h = [i[2] for i in A[0] if i[3] == 'VII']
print(int((sum(h) / len(h)) * 10000))


https://education.yandex.ru/ege/inf/task/ec0f96eb-6730-4a8e-9f28-4f6b71731c69