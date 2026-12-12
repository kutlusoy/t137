"""Toy integration; 4-bit outer address, not secure."""
import hypertree_demo as ht
import fors_demo as f
from hashlib import shake_256

def context(w,pk,m):
 return shake_256(b'T137/FH1'+bytes([w])+pk+m).digest(w)
def sign(w,s,m):
 pk=ht.key(w,s);d=context(w,pk,m);idx=d[0]&15
 fs=ht.H(w,6,s,bytes([idx]));fp=f.key(w,fs,8,8)
 return fp+f.sign(w,fs,fp,d,8,8)+ht.sign(w,s,bytes([idx])+fp)
def verify(w,pk,m,sig):
 if w not in (32,48,64) or len(pk)!=w or len(sig)!=(73+2*(2*w+5))*w:return False
 d=context(w,pk,m);fp=sig[:w]
 return f.verify(w,fp,d,sig[w:73*w],8,8) and ht.verify(w,pk,bytes([d[0]&15])+fp,sig[73*w:])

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
