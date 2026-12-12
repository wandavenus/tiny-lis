import os,bisect
n=os.listdir('/input')[0]
a=map(int,open('/input/'+n).read().split())
r=[]
for _ in range(next(a)):
 t=[]
 for _ in range(next(a)):
  x=next(a);i=bisect.bisect_left(t,x);t[i:i+1]=[x]
 r+=len(t),
print(*r,sep='\n',file=open('/output/'+n[:-2]+'out','w'))