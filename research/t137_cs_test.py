from hashlib import shake_256
from hmac import compare_digest
from functools import lru_cache
N=16; L=34; S=255
@lru_cache(maxsize=1)
def table():
 t=[[1]+[0]*S]
 for _ in range(L):
  row=[];v=0
  for j in range(S+1):
   v+=t[-1][j]
   if j>=16:v-=t[-1][j-16]
   row.append(v)
  t.append(row)
 return t
def rank(m):
 t=table();total=t[L][S];b=(total-1).bit_length();size=(b+7)//8
 for attempt in range(128):
  r=int.from_bytes(shake_256(b'T137/CS16/rank/v2'+bytes([attempt])+m).digest(size),'big')&((1<<b)-1)
  if r<total:return r
 raise ValueError('sampling exhausted')
def encode(m):
 if len(m)!=N:raise ValueError('digest length')
 r=rank(m);s=S;t=table();out=[]
 for k in range(L-1,-1,-1):
  for x in range(min(15,s)+1):
   c=t[k][s-x]
   if r<c:break
   r-=c
  out.append(x);s-=x
 return out
def H(tag,*p):return shake_256(b'T137/CS16/test/v1'+bytes([tag])+b''.join(p)).digest(N)
def chain(a,i,x,start,end):
 for j in range(start,end):x=H(1,a,bytes([i,j]),x)
 return x
def secret(s,a,i):return H(2,s,a,bytes([i]))
def key(s,a):return H(3,a,*[chain(a,i,secret(s,a,i),0,15) for i in range(L)])
def sign(s,a,m):return b''.join(chain(a,i,secret(s,a,i),0,d) for i,d in enumerate(encode(m)))
def verify(pk,a,m,sig):
 if len(pk)!=N or len(a) not in (16,32) or len(m)!=N or len(sig)!=L*N:return False
 return compare_digest(pk,H(3,a,*[chain(a,i,sig[i*N:(i+1)*N],d,15) for i,d in enumerate(encode(m))]))
if __name__=='__main__':
 import time
 times=[]
 for j in range(100):
  s=H(4,j.to_bytes(4,'big'));a=H(5,s);m=H(6,s);pk=key(s,a);sig=sign(s,a,m)
  t=time.perf_counter();assert verify(pk,a,m,sig);times.append(time.perf_counter()-t)
  assert not verify(pk,a,H(7,m),sig)
  assert not verify(pk,a,m,sig[:-1])
  assert not verify(pk,a,m,bytes([sig[0]^1])+sig[1:])
  assert not verify(pk,H(8,a),m,sig)
 print('500 assertions passed; signature bytes',len(sig),'mean verify us',sum(times)/len(times)*1e6)
