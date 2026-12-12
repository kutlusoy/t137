"""Exact fixed-target exposure bounds for a shared leaf pool."""
from math import comb

def candidates(q, bits=128):
    for h in range(8,25):
        N=1<<h
        for k in range(2,65):
            u=min(q*k,N)
            if comb(u,k)*(1<<bits)>comb(N,k):
                continue
            # Maximum number of occupied nodes at each depth.
            # Missing siblings = 2*parents - children.
            path=2+sum(min(k,1<<d) for d in range(1,h))-k
            yield k+path,h,k,path

if __name__=='__main__':
    for q in (2,16,256):
        n,h,k,p=min(candidates(q))
        print(q,h,k,p,[n*w for w in (32,48,64)])
