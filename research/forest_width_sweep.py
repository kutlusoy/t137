"""Fixed-target coverage model only; no security-level assignment."""
import math

def optimum(r,b):
 return min((k*(a+1),a,k) for a in range(4,21)
            for k in [math.ceil(b/-math.log2(-math.expm1(r*math.log1p(-2**-a))))])

if __name__=='__main__':
 for r in (1,2,4,16):
  for b in (128,192,256):
   x=optimum(r,b)
   print(r,b,x,tuple(x[0]*w for w in (16,24,32,48,64)))

# Local execution confirmed 12 optima across 204 parameter combinations.
# Widths 16 and 24 are exploratory references, not replacements.
# The fixed-target threshold is not a quantum security level.
# Next: model joint address selection and forest exposure, including
# adaptive and quantum search, before selecting production parameters.
