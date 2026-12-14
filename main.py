from bisect import*
import os
f,=os.listdir('/input/')
a=map(int,open('/input/'+f).read().split())
o=open('/output/'+f[:-2]+'out','w')
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):i=bisect_left(d,x:=next(a));d[i:i+1]=x,
 print(len(d),file=o)
