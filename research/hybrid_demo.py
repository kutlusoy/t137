"""Toy stateless hierarchy; deliberately small parameters, not secure."""
from hashlib import shake_256
from hmac import compare_digest

def H(w,t,*p): return shake_256(b'T137/hybrid/v1'+bytes([w,t])+b''.join(p)).digest(w)
def tree(w,leaves):
 a=[leaves]
 while len(a[-1])>1:
  v=a[-1];a.append([H(w,1,v[i],v[i+1]) for i in range(0,len(v),2)])
 return a
def path(a,i):return b''.join(v[(i>>d)^1] for d,v in enumerate(a[:-1]))
def root(w,v,i,p):
 for d in range(len(p)//w):
  x=p[d*w:(d+1)*w];v=H(w,1,x,v) if (i>>d)&1 else H(w,1,v,x)
 return v
def forest(w,s,i):
 return [tree(w,[H(w,2,H(w,3,s,bytes([i,j,l]))) for l in range(16)]) for j in range(4)]
def setup(w,s):
 f=[forest(w,s,i) for i in range(8)]
 return f,tree(w,[H(w,4,*(a[-1][0] for a in b)) for b in f])
def select(w,pk,m):
 d=H(w,5,pk,m);return d[0]&7,[x&15 for x in d[1:5]]
def sign(w,s,m):
 f,a=setup(w,s);i,ls=select(w,a[-1][0],m)
 return b''.join(H(w,3,s,bytes([i,j,l]))+path(f[i][j],l) for j,l in enumerate(ls))+path(a,i)
def verify(w,pk,m,sig):
 if w not in (32,48,64) or len(pk)!=w or len(sig)!=23*w:return False
 i,ls=select(w,pk,m);r=[]
 for j,l in enumerate(ls):
  p=sig[j*5*w:(j+1)*5*w];r.append(root(w,H(w,2,p[:w]),l,p[w:]))
 return compare_digest(pk,root(w,H(w,4,*r),i,sig[20*w:]))
if __name__=='__main__':
 for w in (32,48,64):
  s=bytes(w);_,a=setup(w,s);pk=a[-1][0]
  for j in range(10):
   m=bytes([j]);sig=sign(w,s,m)
   assert verify(w,pk,m,sig)
   assert not verify(w,pk,m,sig[:-1])
   assert not verify(w,pk,m,bytes([sig[0]^1])+sig[1:])
  print(w,len(sig),30)
