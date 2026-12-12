"""Independent uniform exposure model, not adaptive or quantum security."""
import math

for w in (32,48,64):
    for q in (2,16,256):
        candidates=[]
        for a in range(4,21):
            logp=math.log2(-math.expm1(q*math.log1p(-2**-a)))
            k=math.ceil(128/-logp)
            candidates.append((w*k*(a+1),a,k,k*a))
        print(w,q,min(candidates))

# Executed locally, 153 parameter combinations.
# Output fields: width, exposures, (bytes, tree height, trees, path hashes).
# 32 2 (4608,17,8,136)
# 32 16 (5376,20,8,160)
# 32 256 (7392,20,11,220)
# 48 2 (6912,17,8,136)
# 48 16 (8064,20,8,160)
# 48 256 (11088,20,11,220)
# 64 2 (9216,17,8,136)
# 64 16 (10752,20,8,160)
# 64 256 (14784,20,11,220)
# Excludes outer authentication, nonce, encoding and root compression.
# Large trees impose substantial signer work.
# Fixed-target independent coverage does not establish EUF-CMA security.
