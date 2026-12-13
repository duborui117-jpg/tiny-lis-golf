from glob import*
from bisect import*
f,=glob('/input/*');o=open(f.replace('in','out'),'w')
for s in list(open(f))[2::2]:
 d=[]
 for x in map(int,s.split()):i=bisect(d,x);d[i:i+1]=x+1,
 print(len(d),file=o)