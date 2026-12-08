import re
import numpy as np
d,m=[x.split(" is ")for x in open("07.txt").read().split("\n")],[]
c=sorted(set([x for a, b in d for x in re.findall(r".* from (.*)",b)+[y for x in re.findall(r"between (.*) and (.*)",b) for y in x]+[a]]))
for aa, eq in d:
    if "at" in eq: m.append([1 if k==aa else 0 for k in c]+list(map(int,eq.strip("at ").split(","))))
    elif "from" in eq and (p:=eq.split(" from ")): m.append([1 if k==aa else -1 if k==p[1] else 0 for k in c]+list(map(int,p[0].split(","))))
    elif "between" in eq: m.append([2 if k==aa else -1 if k in eq.strip("between ").split(" and ") else 0 for k in c]+[0,0])
X=np.array(m)
A,b=X[:,:-2],X[:,-2:]
Sx,Sy=[np.round(np.linalg.lstsq(A,b[:,i])[0]).astype(int) for i in range(2)]
print(Sx[c.index("SHOVEL")],Sy[c.index("SHOVEL")],Sx[c.index("X")],Sy[c.index("X")])