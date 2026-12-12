"""Experimental one-time signature. Never reuse a key."""
import hashlib,hmac,math

def H(w,x): return {32:hashlib.sha256,48:hashlib.sha384,64:hashlib.sha512}[w](x).digest()
def params(w):
 n=2
 while math.comb(512+n-1,n-1)<2**(8*w): n+=1
 return n

def digits(k,n,s=512):
 out=[]
 while n>1:
  for i in range(s+1):
   c=math.comb(s-i+n-2,n-2)
   if k<c: break
   k-=c
  out.append(i);s-=i;n-=1
 return out+[s]
def chain(w,i,x,start,end):
 for j in range(start,end): x=H(w,b'T137/chain/v1'+i.to_bytes(2,'big')+j.to_bytes(2,'big')+x)
 return x
def secret(seed,w,i): return hmac.digest(seed,b'T137/secret/v1'+bytes([w])+i.to_bytes(2,'big'),'sha512')[:w]
def key(seed,w): return H(w,b'T137/key/v1'+b''.join(chain(w,i,secret(seed,w,i),0,512) for i in range(params(w))))
def positions(pk,nonce,msg):
 w=len(pk); d=hashlib.shake_256(b'T137/binding/v1'+bytes([w,w])+pk+nonce+len(msg).to_bytes(4,'big')+msg).digest(w)
 return digits(int.from_bytes(d,'big'),params(w))
def sign(seed,pk,nonce,msg):
 w=len(pk);return b''.join(chain(w,i,secret(seed,w,i),0,512-v) for i,v in enumerate(positions(pk,nonce,msg)))
def verify(pk,nonce,msg,sig):
 w=len(pk)
 if w not in (32,48,64) or len(nonce)!=w or len(msg)>1048576 or len(sig)!=params(w)*w:return False
 return hmac.compare_digest(pk,H(w,b'T137/key/v1'+b''.join(chain(w,i,sig[i*w:(i+1)*w],512-v,512) for i,v in enumerate(positions(pk,nonce,msg)))))
if __name__=='__main__':
 import time
 for w in (32,48,64):
  seed=bytes(range(64));pk=key(seed,w);nonce=bytes(w);msg=b'test';sig=sign(seed,pk,nonce,msg)
  t=time.perf_counter();assert verify(pk,nonce,msg,sig);dt=time.perf_counter()-t
  assert not verify(pk,nonce,b'bad',sig);assert not verify(pk,nonce,msg,sig[:-1]);assert not verify(pk,nonce,msg,bytes([sig[0]^1])+sig[1:]);print(w,params(w),len(sig),dt)
