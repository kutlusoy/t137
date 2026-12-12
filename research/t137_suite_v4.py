"""Experimental stateless signature. Experimental compact parameters; never use for funds."""
import t137_cs_test as cs
from streaming_tree import streaming
from hashlib import shake_256
from hmac import compare_digest
from secrets import token_bytes
N=16; HEIGHTS=(13,13,12,12,10); D=len(HEIGHTS); K=10; A=13
SIZE=N*(1+K*(A+1)+D*cs.L+sum(HEIGHTS))
SEED_SIZE=32
SUITE=b'T137/suite/v4'+bytes([SEED_SIZE,N,D,K,A,cs.L,cs.S,15,*HEIGHTS])
def derive(s,role):
 if len(s)!=SEED_SIZE:raise ValueError('seed length')
 return shake_256(SUITE+b'\x00'+bytes([role])+s).digest(SEED_SIZE)
def F(pub,tag,*p):return shake_256(SUITE+pub+bytes([tag])+b''.join(p)).digest(N)
def address(pub,l,t,i):return pub+bytes([l])+t.to_bytes(8,'big')+i.to_bytes(7,'big')
def tree(pub,leaves,a):
 v=[leaves]
 while len(v[-1])>1:
  x=v[-1];v.append([F(pub,1,a,bytes([len(v)]),i.to_bytes(4,'big'),x[2*i],x[2*i+1]) for i in range(len(x)//2)])
 return v
def path(v,i):return b''.join(x[(i>>j)^1] for j,x in enumerate(v[:-1]))
def root(pub,x,i,p,a):
 for j in range(len(p)//N):
  y=p[j*N:(j+1)*N];x=F(pub,1,a,bytes([j+1]),(i>>1).to_bytes(4,'big'),*((y,x) if i&1 else (x,y)));i>>=1
 return x
def ht(pub,s,l,t,i=0):
 a=address(pub,l,t,0)
 return streaming((cs.key(s,address(pub,l,t,j)) for j in range(1<<HEIGHTS[l])),HEIGHTS[l],i,lambda h,j,x,y:F(pub,1,a,bytes([h]),j.to_bytes(4,'big'),x,y))
def key(s):
 pub=derive(s,4)[:N]
 return pub+ht(pub,derive(s,1),D-1,0)[0]
def select(pk,r,m):
 x=int.from_bytes(shake_256(SUITE+b'\x06'+pk+r+m).digest(24),'big');return x&((1<<(sum(HEIGHTS)))-1),[(x>>(sum(HEIGHTS)+j*A))&((1<<A)-1) for j in range(K)]
def sign(s,m,pk=None):
 if pk is None:pk=key(s)
 if len(pk)!=2*N:raise ValueError('public key length')
 pub=derive(s,4)[:N]
 if not compare_digest(pub,pk[:N]):raise ValueError('public seed mismatch')
 chain_seed=derive(s,1);forest_seed=derive(s,2);nonce_seed=derive(s,3)
 r=shake_256(SUITE+b'\x07'+nonce_seed+token_bytes(N)+pk+m).digest(N);idx,ls=select(pk,r,m);out=[r];roots=[]
 for j,i in enumerate(ls):
  a=address(pub,255,idx,j);secret=lambda z:F(pub,3,forest_seed,a,z.to_bytes(2,'big'));rt,p=streaming((F(pub,4,a,secret(z)) for z in range(1<<A)),A,i,lambda h,j,x,y:F(pub,1,a,bytes([h]),j.to_bytes(4,'big'),x,y));out.extend([secret(i),p]);roots.append(rt)
 x=F(pub,5,*roots)
 for l in range(D):
  t,i=divmod(idx,1<<HEIGHTS[l]);rt,p=ht(pub,chain_seed,l,t,i);out.extend([cs.sign(chain_seed,address(pub,l,t,i),x),p]);x=rt;idx=t
 if not compare_digest(pk[N:],x):raise ValueError('public key mismatch')
 return b''.join(out)
def verify(pk,m,sig):
 if len(pk)!=2*N or len(sig)!=SIZE:return False
 pub=pk[:N]
 idx,ls=select(pk,sig[:N],m);off=N;roots=[]
 for j,i in enumerate(ls):
  a=address(pub,255,idx,j);roots.append(root(pub,F(pub,4,a,sig[off:off+N]),i,sig[off+N:off+(A+1)*N],a));off+=(A+1)*N
 x=F(pub,5,*roots)
 for l in range(D):
  t,i=divmod(idx,1<<HEIGHTS[l]);a=address(pub,l,t,i);v=[]
  for j,b in enumerate(cs.encode(x)):
   v.append(cs.chain(a,j,sig[off:off+N],b,15));off+=N
  x=root(pub,cs.H(3,a,*v),i,sig[off:off+HEIGHTS[l]*N],address(pub,l,t,0));off+=HEIGHTS[l]*N;idx=t
 return compare_digest(pk[N:],x)
if __name__=='__main__':
 s=token_bytes(SEED_SIZE);pk=key(s)
 for j in range(1):
  m=bytes([j]);sig=sign(s,m,pk);assert verify(pk,m,sig);assert not verify(pk,m+b'x',sig);assert not verify(pk,m,sig[:-1]);assert not verify(pk,m,bytes([sig[0]^1])+sig[1:])
 print('4 assertions passed;',SIZE,'bytes; unvalidated parameters')
