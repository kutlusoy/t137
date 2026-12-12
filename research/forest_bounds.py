"""Fixed-target coverage model, not an unforgeability bound."""
import math

def estimate(a,q,k):
    p=-math.expm1(q*math.log1p(-2**-a))
    return -k*math.log2(p), k*(a+1)*32

if __name__=='__main__':
    for a in (8,10,12,14,16):
        for k in range(1,100):
            bits,size=estimate(a,16,k)
            if bits>=128:
                print(a,k,round(bits,2),size)
                break
