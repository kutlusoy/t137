from math import comb
from hashlib import shake_256
from time import perf_counter

def unrank(r,n,s):
 out=[]
 while n>1:
  for i in range(s+1):
   c=comb(s-i+n-2,n-2)
   if r<c:break
   r-=c
  out.append(i);s-=i;n-=1
 return out+[s]

def sample(m,n):
 c=comb(511+n,n-1);b=(c-1).bit_length()
 for i in range(128):
  r=int.from_bytes(shake_256(b'T137/encoder/v2'+i.to_bytes(2,'big')+m).digest((b+7)//8),'big')&((1<<b)-1)
  if r<c:return unrank(r,n,512)
 raise ValueError('sampling exhausted')

def wots_digits(m,w):
 d=shake_256(m).digest(w)
 a=[v for x in d for v in (x>>4,x&15)]
 c=sum(15-v for v in a)
 return a+[c>>8,(c>>4)&15,c&15]

if __name__=='__main__':
 for w,n in [(32,56),(48,100),(64,154)]:
  for name,fn in [('constant',lambda m:sample(m,n)),('wots',lambda m:wots_digits(m,w))]:
   t=perf_counter(); vs=[fn(i.to_bytes(4,'big')) for i in range(1000)];dt=(perf_counter()-t)*1000
   assert all(len(v)==len(vs[0]) for v in vs)
   if name=='constant':assert all(sum(v)==512 for v in vs)
   else:assert all(sum(v[:-3])+256*v[-3]+16*v[-2]+v[-1]==30*w for v in vs)
   print(w,name,len(vs[0])*w,min(map(sum,vs)),max(map(sum,vs)),round(dt,2))

# Actual local execution: 6000 encodings.
# width, encoder, raw bytes, min digit sum, max digit sum, total ms
# 32 constant 1792 512 512 234.4
# 32 wots 2144 375 585 7.03
# 48 constant 4800 512 512 544.68
# 48 wots 4752 600 870 8.01
# 64 constant 9856 512 512 1108.0
# 64 wots 8384 795 1140 9.64
# Encoding only, not full WOTS+ or verification benchmark.
