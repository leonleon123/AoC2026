import re
from collections import defaultdict
from math import sqrt
import numpy as np

d=[re.split("-|,", a) for a in open("06.txt").read().split("\n")]
m=defaultdict(lambda: [])
for x, *rest in d:
    for r in rest:
        m[x].append(r)
        m[r].append(x)

s=min(m,key=lambda k: len(m[k]))
q,v,d,c,n=[(s, (0,0))],{},[(0,1),(1,0),(0,-1),(-1,0)],-1,int(sqrt(len(m)))

while q:
    k, (i,j) = q.pop(0)
    v[k] = (i,j)
    if len(m[k]) == 2: c+=1
    if avail:=[x for x in m[k] if len(m[x]) <= 3 and x not in v]:
        a, di, dj = avail.pop(), *d[c]
        q.append((a, (i+di, j+dj)))

while o := [x for x in m if sum(y in v for y in m[x]) >= 2 and x not in v]:
    for c in o:
        p = []
        for x in m[c]:
            if x in v and not any([pi==v[x][0] or pj==v[x][1] for pi, pj in p]): p.append(v[x])
        (ai, aj), (bi, bj) = p[:2]
        v[c] = (bi, aj) if (ai, bj) in set(v.values()) else (ai, bj)

r1, r2, r3 = (47,30), (29,59), (56,35)

def check_configuration(mt):
    ((x1), (y1)), ((x2), (y2)), ((x3), (y3)) = np.where(mt == 1), np.where(mt == 2), np.where(mt == 3)
    return abs(x1-x2) == abs(r1[0]-r2[0]) and abs(x2-x3) == abs(r2[0]-r3[0]) and abs(y1-y2) == abs(r1[1]-r2[1]) and abs(y2-y3) == abs(r2[1]-r3[1])

def find_configuration():
    mt = np.zeros((n,n))
    for x in v: mt[v[x]] = int(x)
    for i in range(4):
        mt = np.rot90(mt)
        if check_configuration(mt): return mt

mt = find_configuration()
print([x for x in v if v[x] == (n//2, n//2)][0])
print(*np.array(np.where(mt == 2026)).ravel() + (np.array([r1[0],r1[1]]) - np.array(np.where(mt == 1)).ravel()),sep=",")