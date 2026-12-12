"""Uniform independent positions; forward-only exposure model."""
from fractions import Fraction

def exposure(length, signatures):
    return 1-sum((Fraction(length-j,length)**signatures
                  for j in range(1,length)),Fraction(0))/length

if __name__ == '__main__':
    for length in (16,64,256):
        for q in (1,2,16):
            print(length,q,float(exposure(length,q)))

# Executed locally. For length 256:
# 1: 0.501953125
# 2: 0.6686172485351562
# 16: 0.9431092516226334
# A target is exposed if its position is at or after the minimum
# previously revealed position. This is not a full signature model.
# Reject a single forward chain as a reusable ownership proof.
