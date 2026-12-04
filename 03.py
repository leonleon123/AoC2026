import numpy as np
p=np.argwhere(np.array([list(x)for x in open("03.txt").read().split("\n")])=="#")
f=lambda dg,ps=set((i,j)for i,j in p):sum(sum((ii+(jj-j),jj-(ii-i))in ps and(i+(jj-j),j-(ii-i))in ps and(i==ii if not dg else True)for ii,jj in p[(p[:,1]>j)&(p[:,0]>=i)])for i,j in ps)
print(f(False),f(True))
