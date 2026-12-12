"""Experimental Winternitz OTS, not standardized WOTS+. Never reuse keys."""
import hashlib,hmac

def H(w,tag,*parts):
 return hashlib.shake_256(tag+bytes([w])+b''.join(parts)).digest(w)
def digits(m,w):
 a=[v for x in H(w,b'M',m) for v in (x>>4,x&15)]; c=sum(15-v for v in a);return a+[c>>8,(c>>4)&15,c&15]
def chain(w,p,i,x,a,b):
 for j in range(a,b):x=H(w,b'C',p,i.to_bytes(2,'big'),bytes([j]),x)
 return x
def secret(w,s,i):return H(w,b'S',s,i.to_bytes(2,'big'))
def key(w,s,p):return H(w,b'K',p,b''.join(chain(w,p,i,secret(w,s,i),0,15) for i in range(2*w+3)))
def sign(w,s,p,m):return b''.join(chain(w,p,i,secret(w,s,i),0,d) for i,d in enumerate(digits(m,w)))
def verify(w,p,pk,m,sig):
 if w not in (32,48,64) or len(p)!=w or len(pk)!=w or len(sig)!=(2*w+3)*w:return False
 return hmac.compare_digest(pk,H(w,b'K',p,b''.join(chain(w,p,i,sig[i*w:(i+1)*w],d,15) for i,d in enumerate(digits(m,w)))))
if __name__=='__main__':
 import time,statistics
 for w in (32,48,64):
  times=[]; checks=0
  for j in range(30):
   s=H(w,b'T',bytes([j]));p=H(w,b'P',bytes([j]));m=b'test';pk=key(w,s,p);sig=sign(w,s,p,m)
   t=time.perf_counter_ns();assert verify(w,p,pk,m,sig);times.append(time.perf_counter_ns()-t)
   assert not verify(w,p,pk,m+b'x',sig);assert not verify(w,p,pk,m,sig[:-1]);assert not verify(w,p,pk,m,bytes([sig[0]^1])+sig[1:]);checks+=4
  print(w,len(sig),checks,round(statistics.median(times)/1000,1))
# Local execution: 32 2144 120 536.2; 48 4752 120 900.8; 64 8384 120 1227.5
# Independent seeds required for each OTS. SHAKE256 output width is not a security rating.
