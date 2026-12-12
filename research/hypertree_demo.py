"""Toy addressed Winternitz hypertree, not a secure signature scheme."""
from hashlib import shake_256
from hmac import compare_digest

def H(w,t,*p): return shake_256(b'T137/HT1'+bytes([w,t])+b''.join(p)).digest(w)
def addr(layer,tree,leaf): return bytes([layer,tree,leaf])
def digits(w,m):
 a=[v for x in m for v in (x>>4,x&15)];c=sum(15-v for v in a);return a+[c>>8,(c>>4)&15,c&15]
def chain(w,a,i,x,start,end):
 for j in range(start,end):x=H(w,1,a,i.to_bytes(2,'big'),bytes([j]),x)
 return x
def secret(w,s,a,i):return H(w,2,s,a,i.to_bytes(2,'big'))
def leaf(w,s,a):return H(w,3,a,*[chain(w,a,i,secret(w,s,a,i),0,15) for i in range(2*w+3)])
def tree(w,s,l,t):
 v=[leaf(w,s,addr(l,t,i)) for i in range(4)];u=[H(w,4,bytes([l,t,0,i]),v[2*i],v[2*i+1]) for i in range(2)];return v,u,H(w,4,bytes([l,t,1,0]),*u)
def key(w,s):return tree(w,s,1,0)[2]
def sign(w,s,m):
 pk=key(w,s);d=H(w,5,pk,m);idx=d[0]&15;out=[]
 for l in range(2):
  t=idx>>2;i=idx&3;a=addr(l,t,i);v,u,r=tree(w,s,l,t)
  out.extend(chain(w,a,j,secret(w,s,a,j),0,b) for j,b in enumerate(digits(w,d)))
  out.extend([v[i^1],u[(i>>1)^1]]);d=r;idx=t
 return b''.join(out)
def verify(w,pk,m,sig):
 if w not in (32,48,64) or len(pk)!=w or len(sig)!=2*(2*w+5)*w:return False
 d=H(w,5,pk,m);idx=d[0]&15;off=0
 for l in range(2):
  t=idx>>2;i=idx&3;a=addr(l,t,i);v=[]
  for j,b in enumerate(digits(w,d)):
   v.append(chain(w,a,j,sig[off:off+w],b,15));off+=w
  r=H(w,3,a,*v)
  for h in range(2):
   x=sig[off:off+w];off+=w;r=H(w,4,bytes([l,t,h,i>>1]),*((x,r) if i&1 else (r,x)));i>>=1
  d=r;idx=t
 return compare_digest(pk,d)
if __name__=='__main__':
 for w in (32,48,64):
  s=bytes(w);pk=key(w,s)
  for j in range(8):
   m=bytes([j]);sig=sign(w,s,m);assert verify(w,pk,m,sig);assert not verify(w,pk,m+b'x',sig);assert not verify(w,pk,m,sig[:-1]);assert not verify(w,pk,m,bytes([sig[0]^1])+sig[1:])
  print(w,len(sig),32)
