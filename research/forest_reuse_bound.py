"""Conditional fixed-target coverage model, not a quantum security proof."""
import math

def sweep(r,w):
 return min((w*k*(a+1),a,k) for a in range(4,21)
            for k in [math.ceil(256/-math.log2(-math.expm1(r*math.log1p(-2**-a))))])

if __name__=='__main__':
 for r in (1,2,4,16):
  for w in (32,48,64):
   print(r,w,sweep(r,w))

# Executed locally: minimum bytes for r=1,2,4,16 at width 32:
# 8704, 9216, 9728, 10752.
# Assumes independent uniform leaf selection and a fixed forest.
# Excludes outer authentication and does not model adaptive or quantum queries.
