d=[x for x in open("01.txt").read().split('\n')]
c=sorted([(int(x),d.count(x))for x in set(d)],key=lambda x:x[1])
print(c[-1][0]*c[-2][0]*c[-3][0],c[0][0]*c[1][0]*c[2][0])