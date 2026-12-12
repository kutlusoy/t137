"""Naive single-tree model, not a complete security bound."""
from math import comb

for w in (32,48,64):
    n=2
    while comb(511+n,n-1)<2**(8*w):
        n+=1
    for q in (20,32,40):
        # Union bound for independent uniform leaf selection.
        h=128+2*q-1
        print(w,q,h,(n+h+1)*w)

# Executed locally:
# 32 20 167 7168
# 32 32 191 7936
# 32 40 207 8448
# 48 20 167 12864
# 48 32 191 14016
# 48 40 207 14784
# 64 20 167 20608
# 64 32 191 22144
# 64 40 207 23168
# Includes nonce, OTS and authentication path only.
# Excludes serialization and any explicit leaf index.
# Does not bound adversarial or quantum leaf selection.
# Reject naive single-tree construction; investigate few-time
# signatures and hierarchical authentication instead.
