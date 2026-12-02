d=[0]+["roygbv".index(x) for x in open("02.txt").read()]
f=lambda a:sum((y-x)%6 if x!=y else 6 for x,y in zip(a[:-1],a[1:]))
print(f(d),f(sorted(d,key=lambda x:6-x if x!=0 else x)))