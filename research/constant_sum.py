"""Bounded constant-sum encoding experiment, not a signature scheme."""
from functools import lru_cache

@lru_cache(None)
def count(n, s, w):
    if n == 0:
        return int(s == 0)
    if s < 0 or s > n*w:
        return 0
    return sum(count(n-1,s-i,w) for i in range(min(w,s)+1))

def unrank(k,n,s,w):
    if not 0 <= k < count(n,s,w):
        raise ValueError('Invalid rank')
    out=[]
    while n:
        for i in range(min(w,s)+1):
            c=count(n-1,s-i,w)
            if k<c:
                out.append(i); s-=i; n-=1; break
            k-=c
    return tuple(out)

if __name__=='__main__':
    from itertools import product
    for n in range(1,6):
        for s in range(n*3+1):
            expected=[v for v in product(range(4),repeat=n) if sum(v)==s]
            assert [unrank(k,n,s,3) for k in range(len(expected))]==expected
            assert count(n,s,3)==len(expected)
    print('All 1364 vectors verified')
    for w in (15,31,63,255):
        n=1
        while count(n,n*w//2,w)<2**256: n+=1
        print(w,n,n*32,n*w//2)
