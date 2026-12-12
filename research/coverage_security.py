"""Exact fixed-target model; not a quantum security reduction."""
from math import comb

for q in (2,16,256):
    for b in (128,256):
        best=min((2+sum(min(k,1<<d) for d in range(1,h)),h,k)
                 for h in range(8,25) for k in range(2,65)
                 if comb(min(q*k,1<<h),k)*(1<<b)<=comb(1<<h,k))
        print(q,b,best,[best[0]*w for w in (32,48,64)])

# Executed locally, 6426 parameter combinations.
# q, target bits, (elements, height, leaves), component bytes
# 2 128 (141,22,7) [4512,6768,9024]
# 2 256 (276,24,13) [8832,13248,17664]
# 16 128 (168,23,8) [5376,8064,10752]
# 16 256 (336,24,16) [10752,16128,21504]
# 256 128 (236,24,11) [7552,11328,15104]
# 256 256 (469,24,23) [15008,22512,30016]
# Bounds on component size within the searched parameter range.
# No outer authentication or adaptive security reduction.
# Further parameter sweeps alone do not resolve stateless security.
