"""Conditional repetition model, not a general proof size lower bound."""
from math import ceil, log2

def rounds(bits, quantum=False):
    return ceil(bits*(2 if quantum else 1)/log2(1.5))

if __name__ == '__main__':
    for bits in (128,192,256):
        for quantum in (False,True):
            r=rounds(bits,quantum)
            print(bits,quantum,r,r*5344,4000//r)

# Executed locally with Python:
# 128 False 219 1170336 18
# 128 True 438 2340672 9
# 192 False 329 1758176 12
# 192 True 657 3511008 6
# 256 False 438 2340672 9
# 256 True 876 4681344 4
# Assumes independent repetition with error 2/3 and existing
# nominal round size. Quantum column is a search heuristic only.
# Reject this implementation as a compact signature candidate,
# not MPC-in-the-head in general.
