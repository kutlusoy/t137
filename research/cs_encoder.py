"""Injective bounded composition encoder for CS16/32/64."""
from time import perf_counter
from hashlib import shake_256

def table(n,b,s):
 t=[[1]+[0]*s]
 for _ in range(n):
  row=[];v=0
  for j in range(s+1):
   v+=t[-1][j]
   if j>=b:v-=t[-1][j-b]
   row.append(v)
  t.append(row)
 return t

def encode(r,n,b,s,t):
 if not 0<=r<t[n][s]:raise ValueError('rank')
 out=[]
 for k in range(n-1,-1,-1):
  for x in range(min(b-1,s)+1):
   c=t[k][s-x]
   if r<c:break
   r-=c
  out.append(x);s-=x
 return out

def decode(v,b,s,t):
 r=0
 for k,x in zip(range(len(v)-1,-1,-1),v):
  if not 0<=x<b or x>s:raise ValueError('digit')
  r+=sum(t[k][s-y] for y in range(x));s-=x
 if s:raise ValueError('sum')
 return r

if __name__=='__main__':
 for b,n,s in [(16,34,255),(32,27,418),(64,23,724)]:
  t=table(n,b,s);assert t[n][s]>=2**128
  start=perf_counter()
  for i in range(1000):
   r=int.from_bytes(shake_256(i.to_bytes(4,'big')).digest(16),'big')
   v=encode(r,n,b,s,t)
   assert sum(v)==s and decode(v,b,s,t)==r
  print(b,1000,perf_counter()-start)
