"""Fixed-address FORS coverage model, not a security proof."""
from math import log2, log1p, expm1

def coverage_bits(r,a=13,k=10):
    return -k*log2(-expm1(r*log1p(-2**-a)))

if __name__=='__main__':
    for r in (1,2,4,16,256):
        b=coverage_bits(r)
        print(r,round(b,3),round(45+b,3),round((45+b)/2,3))
    assert coverage_bits(1)==130
    assert all(coverage_bits(r)>coverage_bits(r+1) for r in range(1,100))
