"""Experimental forest component, not a many-time signature."""
from hashlib import shake_256
from hmac import compare_digest

def H(w,t,*p): return shake_256(t+bytes([w])+b''.join(p)).digest(w)
def addr(j,i): return j.to_bytes(2,'big')+i.to_bytes(4,'big')
def secret(w,s,j,i): return H(w,b'S',s,addr(j,i))
def tree(w,s,j,h):
 a=[[H(w,b'L',addr(j,i),secret(w,s,j,i)) for i in range(1<<h)]]
 for d in range(h):
  v=a[-1];a.append([H(w,b'N',addr(j,d),v[i],v[i+1]) for i in range(0,len(v),2)])
 return a
def indices(w,pk,m,k,h):
 r=int.from_bytes(H(w,b'M',pk,m),'big');return [(r>>(j*h))&((1<<h)-1) for j in range(k)]
def key(w,s,k,h): return H(w,b'K',*(tree(w,s,j,h)[-1][0] for j in range(k)))
def sign(w,s,pk,m,k,h):
 out=[]
 for j,i in enumerate(indices(w,pk,m,k,h)):
  a=tree(w,s,j,h);out.extend([secret(w,s,j,i)]+[a[d][(i>>d)^1] for d in range(h)])
 return b''.join(out)
def verify(w,pk,m,sig,k,h):
 if w not in (32,48,64) or not 1<=h<=12 or not 1<=k<=64 or k*h>8*w or len(pk)!=w or len(sig)!=w*k*(h+1):return False
 roots=[];off=0
 for j,i in enumerate(indices(w,pk,m,k,h)):
  v=H(w,b'L',addr(j,i),sig[off:off+w]);off+=w
  for d in range(h):
   x=sig[off:off+w];off+=w
   v=H(w,b'N',addr(j,d),*( (x,v) if (i>>d)&1 else (v,x)))
  roots.append(v)
 return compare_digest(pk,H(w,b'K',*roots))
if __name__=='__main__':
 for w in (32,48,64):
  k,h=8,8;s=bytes(w);pk=key(w,s,k,h);count=0
  for i in range(10):
   m=bytes([i]);sig=sign(w,s,pk,m,k,h)
   assert verify(w,pk,m,sig,k,h)
   assert not verify(w,pk,m+b'x',sig,k,h)
   assert not verify(w,pk,m,sig[:-1],k,h)
   assert not verify(w,pk,m,bytes([sig[0]^1])+sig[1:],k,h)
   count+=4
  print(w,len(sig),count,k*(h+1)+2)
