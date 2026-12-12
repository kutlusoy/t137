"""Component costs only; not a stateless security proof."""
from math import comb

for w in (32,48,64):
    n=next(n for n in range(2,1000) if comb(512+n-1,n-1)>=2**(8*w))
    for d in (7,14,21):
        print(w,n,d,(d*n+168)*w,d*512+167)

# Executed locally. Seven layers:
# 32 56 7 17920 3751
# 48 100 7 41664 3751
# 64 154 7 79744 3751
# Assumes 167 total authentication levels and one nonce.
# Excludes endpoint compression, message binding and encoding.
# Upper-layer OTS must authenticate fixed child roots.
# No few-time component or complete security reduction.
