"""Toy compact integration. No security claim."""
import hypertree_demo as ht
import fors_demo as f

def digest(w,pk,m):
 return ht.H(w,7,pk,m)

def positions(w,d):
 return list(d[1:9])

def forest_sign(w,s,d):
 out=[]
 for j,i in enumerate(positions(w,d)):
  a=f.tree(w,s,j,8)
  out.extend([f.secret(w,s,j,i)]+[a[l][(i>>l)^1] for l in range(8)])
 return b''.join(out)

def forest_root(w,d,sig):
 roots=[]
 for j,i in enumerate(positions(w,d)):
  p=sig[j*9*w:(j+1)*9*w]
  v=f.H(w,b'L',f.addr(j,i),p[:w])
  for l in range(8):
   x=p[(l+1)*w:(l+2)*w]
   v=f.H(w,b'N',f.addr(j,l),*((x,v) if (i>>l)&1 else (v,x)))
  roots.append(v)
 return f.H(w,b'K',*roots)

def sign(w,s,m):
 pk=ht.key(w,s);d=digest(w,pk,m);idx=d[0]&15
 fs=ht.H(w,6,s,bytes([idx]));p=forest_sign(w,fs,d)
 r=forest_root(w,d,p)
 out=[p]
 for l in range(2):
  t=idx>>2;i=idx&3;a=ht.addr(l,t,i);v,u,rt=ht.tree(w,s,l,t)
  out.extend(ht.chain(w,a,j,ht.secret(w,s,a,j),0,b) for j,b in enumerate(ht.digits(w,r)))
  out.extend([v[i^1],u[(i>>1)^1]]);r=rt;idx=t
 return b''.join(out)

def verify(w,pk,m,sig):
 if w not in (32,48,64) or len(pk)!=w or len(sig)!=(72+2*(2*w+5))*w:return False
 d=digest(w,pk,m);idx=d[0]&15;r=forest_root(w,d,sig[:72*w]);off=72*w
 for l in range(2):
  t=idx>>2;i=idx&3;a=ht.addr(l,t,i);v=[]
  for j,b in enumerate(ht.digits(w,r)):
   v.append(ht.chain(w,a,j,sig[off:off+w],b,15));off+=w
  r=ht.H(w,3,a,*v)
  for h in range(2):
   x=sig[off:off+w];off+=w
   r=ht.H(w,4,bytes([l,t,h,i>>1]),*((x,r) if i&1 else (r,x)));i>>=1
  idx=t
 return ht.compare_digest(pk,r)

if __name__=='__main__':
 for w in (32,48,64):
  s=bytes(w);pk=ht.key(w,s)
  for j in range(8):
   m=bytes([j]);sig=sign(w,s,m)
   assert verify(w,pk,m,sig)
   assert not verify(w,pk,m+b'x',sig)
   assert not verify(w,pk,m,sig[:-1])
   assert not verify(w,pk,m,bytes([sig[0]^1])+sig[1:])
  print(w,len(sig),32)
