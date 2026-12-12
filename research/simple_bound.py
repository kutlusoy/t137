from math import comb, log2

def sweep(q=16):
    candidates=[]
    for h in range(8,25):
        for k in range(2,65):
            N=1<<h
            u=min(q*k,N)
            bits=log2(comb(N,k))-log2(comb(u,k))
            if bits>=128:
                path=sum(min(k,1<<level) for level in range(1,h+1))
                candidates.append((k+path,h,k,bits))
    return sorted(candidates)

if __name__=='__main__':
    for q in (2,16,256):
        n,h,k,b=sweep(q)[0]
        print(q,h,k,round(b,2),n,[n*w for w in (32,48,64)])

# Locally executed, 3213 combinations.
# 2 22 7 129.96 153 [4896, 7344, 9792]
# 16 23 8 128.32 182 [5824, 8736, 11648]
# 256 24 11 137.97 256 [8192, 12288, 16384]
# Conservative path upper bound, not a minimum signature size.
# Fixed independent target only; no adaptive or quantum reduction.
# Security is mandatory; prioritize bounded verification.
# Retain additional mechanisms only with demonstrated benefits.
