"""Compare forward-chain exposure after repeated OTS use."""
from random import Random
from cs_encoder import table, encode
N,B,S=34,16,255
M=1<<128
def run():
 t=table(N,B,S);c=t[N][S]
 for q in (2,4,8,16):
  rng=Random(137)
  for spread in (False,True):
   hits=0
   for _ in range(100):
    def draw():
     r=rng.randrange(M)
     return encode(r*c//M if spread else r,N,B,S,t)
    exposed=list(map(min,zip(*(draw() for _ in range(q)))))
    for _ in range(100):
     hits+=all(x>=y for x,y in zip(draw(),exposed))
   print(q,spread,hits,10000)
if __name__=='__main__':run()
