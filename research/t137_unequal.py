"""Experimental stateless signature. Experimental compact parameters; never use for funds."""
import t137_cs_test as cs
from hashlib import shake_256
from hmac import compare_digest
from secrets import token_bytes
N=16; HEIGHTS=(13,13,12,12,10); D=len(HEIGHTS); K=10; A=13
SIZE=N*(1+K*(A+1)+D*cs.L+sum(HEIGHTS))
def F(tag,*p):return shake_256(b'T137/alpha/1'+bytes([tag])+b''.join(p)).digest(N)
def address(l,t,i):return bytes([l])+t.to_bytes(8,'big')+i.to_bytes(7,'big')
def tree(leaves,a):
 v=[leaves]
 while len(v[-1])>1:
  x=v[-1];v.append([F(1,a,bytes([len(v)]),i.to_bytes(4,'big'),x[2*i],x[2*i+1]) for i in range(len(x)//2)])
 return v
def path(v,i):return b''.join(x[(i>>j)^1] for j,x in enumerate(v[:-1]))
def root(x,i,p,a):
 for j in range(len(p)//N):
  y=p[j*N:(j+1)*N];x=F(1,a,bytes([j+1]),(i>>1).to_bytes(4,'big'),*((y,x) if i&1 else (x,y)));i>>=1
 return x
def ht(s,l,t):return tree([cs.key(s,address(l,t,i)) for i in range(1<<HEIGHTS[l])],address(l,t,0))
def key(s):return ht(s,D-1,0)[-1][0]
def select(pk,r,m):
 x=int.from_bytes(shake_256(b'T137/alpha/3/select'+pk+r+m).digest(24),'big');return x&((1<<(sum(HEIGHTS)))-1),[(x>>(sum(HEIGHTS)+j*A))&((1<<A)-1) for j in range(K)]
def sign(s,m):
 pk=key(s);r=token_bytes(N);idx,ls=select(pk,r,m);out=[r];roots=[]
 for j,i in enumerate(ls):
  a=address(255,idx,j);v=[F(3,s,a,z.to_bytes(2,'big')) for z in range(1<<A)];t=tree([F(4,a,x) for x in v],a);out.extend([v[i],path(t,i)]);roots.append(t[-1][0])
 x=F(5,*roots)
 for l in range(D):
  t,i=divmod(idx,1<<HEIGHTS[l]);v=ht(s,l,t);out.extend([cs.sign(s,address(l,t,i),x),path(v,i)]);x=v[-1][0];idx=t
 return b''.join(out)
def verify(pk,m,sig):
 if len(pk)!=N or len(sig)!=SIZE:return False
 idx,ls=select(pk,sig[:N],m);off=N;roots=[]
 for j,i in enumerate(ls):
  a=address(255,idx,j);roots.append(root(F(4,a,sig[off:off+N]),i,sig[off+N:off+(A+1)*N],a));off+=(A+1)*N
 x=F(5,*roots)
 for l in range(D):
  t,i=divmod(idx,1<<HEIGHTS[l]);a=address(l,t,i);v=[]
  for j,b in enumerate(cs.encode(x)):
   v.append(cs.chain(a,j,sig[off:off+N],b,15));off+=N
  x=root(cs.H(3,a,*v),i,sig[off:off+HEIGHTS[l]*N],address(l,t,0));off+=HEIGHTS[l]*N;idx=t
 return compare_digest(pk,x)
if __name__=='__main__':
 s=token_bytes(N);pk=key(s)
 for j in range(1):
  m=bytes([j]);sig=sign(s,m);assert verify(pk,m,sig);assert not verify(pk,m+b'x',sig);assert not verify(pk,m,sig[:-1]);assert not verify(pk,m,bytes([sig[0]^1])+sig[1:])
 print('4 assertions passed;',SIZE,'bytes; unvalidated parameters')
