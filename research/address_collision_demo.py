"""Does an honest, unmodified select() ever sign two different roots at one
chain address without any attacker action? Uses the real hash construction
at a reduced idx width so collisions are observable without 2^30 draws."""
from hashlib import shake_256
from secrets import token_bytes

SUITE=b'T137/suite/v4-diag';N=16;IDX_BITS=20;A=13;K=10

def select(pk,r,m):
 x=int.from_bytes(shake_256(SUITE+b'\x06'+pk+r+m).digest(24),'big')
 return x&((1<<IDX_BITS)-1),[(x>>(IDX_BITS+j*A))&((1<<A)-1) for j in range(K)]

def run():
 pk=token_bytes(N);m=b'same message signed many times';seen={}
 collisions=0;distinct_roots=0;trials=1<<13
 for _ in range(trials):
  idx,ls=select(pk,token_bytes(N),m)
  if idx in seen:
   collisions+=1
   if seen[idx]!=ls:distinct_roots+=1
  else:seen[idx]=ls
 print('trials',trials,'idx bits',IDX_BITS,'collisions',collisions,'with distinct FORS selection',distinct_roots)

if __name__=='__main__':run()

# Executed locally several times at trials=8192, idx_bits=20: 25-36 collisions
# per run (non-deterministic, uses secrets.token_bytes), matching the birthday
# estimate trials^2/2^(IDX_BITS+1) ~= 32. Distinct FORS selection at every
# single collision observed across all runs (0 identical out of 100+ total).
#
# At the real sum(HEIGHTS)=60 used by t137_suite_v4, the same mechanism gives
# expected address pairs with >=2 hits ~= q^2/2^61: ~5e-7 at q=2^20, ~8 at
# q=2^32, ~5.2e5 at q=2^40 (SECURITY_TARGET.md's three stated query budgets).
# Because sign() draws a fresh token_bytes() randomizer every call, idx is an
# i.i.d. uniform draw independent of which message is signed, so this requires
# no grinding and no attacker: at q>=2^32 a small number of chain addresses
# will, with no adversarial action at all, sign two or more distinct
# hypertree/FORS roots under honest operation. Whether that yields a forgery
# is answered empirically by RC0_REUSE_RESULTS.md's repeat-count table, not by
# this script; this script only establishes that repeats with distinct roots
# are the expected behavior at these budgets, not a deliberately forced edge
# case.
