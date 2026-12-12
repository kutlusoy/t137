"""Toy stateless few-time Merkle signature. Not production secure."""
from hashlib import shake_256
from hmac import compare_digest

def H(w,t,*p): return shake_256(t+bytes([w])+b''.join(p)).digest(w)
def tree(w,s,h):
 a=[[H(w,b'L',H(w,b'S',s,i.to_bytes(4,'big'))) for i in range(1<<h)]]
 while len(a[-1])>1:
  v=a[-1];a.append([H(w,b'N',v[i],v[i+1]) for i in range(0,len(v),2)])
 return a
def index(w,pk,m,h):return int.from_bytes(H(w,b'M',pk,m),'big')% (1<<h)
def sign(w,s,a,m):
 h=len(a)-1;i=index(w,a[-1][0],m,h)
 return H(w,b'S',s,i.to_bytes(4,'big'))+b''.join(a[j][(i>>j)^1] for j in range(h))
def verify(w,pk,m,sig,h):
 if w not in (32,48,64) or not 1<=h<=16 or len(pk)!=w or len(sig)!=(h+1)*w:return False
 i=index(w,pk,m,h);v=H(w,b'L',sig[:w])
 for j in range(h):
  x=sig[(j+1)*w:(j+2)*w];v=H(w,b'N',x,v) if (i>>j)&1 else H(w,b'N',v,x)
 return compare_digest(v,pk)
if __name__=='__main__':
 for w in (32,48,64):
  s=bytes(w);a=tree(w,s,8);pk=a[-1][0];m=b'test';sig=sign(w,s,a,m)
  assert verify(w,pk,m,sig,8)
  assert not verify(w,pk,m,sig[:-1],8)
  assert not verify(w,pk,m,bytes([sig[0]^1])+sig[1:],8)
  # A different message selecting the same leaf is a valid forgery.
  j=0
  while True:
   x=j.to_bytes(4,'big')
   if verify(w,pk,x,sig,8):break
   j+=1
  print(w,len(sig),j)
