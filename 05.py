from itertools import product

d=[x.strip("[]") for x in open("05.txt").read().split(" ")]

def compute(cmds: list[str]) -> int:
    v = 0
    for x in cmds:
        if x == "oct": v = int(oct(v)[2:])
        elif x == "bksp": v = v // 10
        elif "->" in x: v = int(str(v).replace(*x.split("->")))
        elif "/" in x: v = v // int(x[1:])
        elif "*" in x: v = v * int(x[1:])
        else: v = int(x) if v == 0 else int(str(v) + x)
    return v


def find_all_possible(cmds: list[str]) -> set[int]:
    q, a = [[]], set()
    while q:
        c = q.pop()
        v = compute(c)
        if v in a or v >= 10_000: continue
        a.add(v)
        for x in cmds: q.append(c + [x])
    return a

print(sum(set(compute(x) for x in product(d, repeat=3))),sum(find_all_possible(d)))