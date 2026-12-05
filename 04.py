def c(a, r):
    v={}
    for i in range(len(a)):
        ri = i % len(r)
        if r[ri] == "?" and a[i] != "?":
            if ri in v and v[ri] != a[i]: return False
            else: v[ri] = a[i]
        elif a[i] != "?" and r[ri] != "?" and a[i] != r[ri]: return False
    return True
def f(s):
    if not s: return 1
    m = len(s)
    for i in range(len(s), 0, -1):
        if c(s, s[:i]) and i < m: m = i
    return m
d=open("04.txt").read().split('\n')
print(sum(f(x) for x in d), f("".join(d)))