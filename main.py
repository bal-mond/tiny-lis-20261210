from bisect import*;import os
f=os.listdir('/input')[0]
a=[*map(int,open('/input/'+f).read().split())]
w=open('/output/'+f[:-2]+'out','w');p=1
while p<len(a):
 l=[]
 for x in a[p+1:p+1+a[p]]:
  j=bisect_left(l,x);l[j:j+1]=x,
 p+=1+a[p];w.write(f'{len(l)}\n')
