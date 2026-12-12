from math import comb
from hashlib import shake_256
from itertools import product

def unrank(r,n,s):
    if not 0<=r<comb(s+n-1,n-1): raise ValueError('rank')
    out=[]
    while n>1:
        for i in range(s+1):
            c=comb(s-i+n-2,n-2)
            if r<c: break
            r-=c
        out.append(i);s-=i;n-=1
    return tuple(out+[s])

def sample(message,n,s):
    c=comb(s+n-1,n-1); b=(c-1).bit_length(); size=(b+7)//8
    for i in range(128):
        r=int.from_bytes(shake_256(b'T137/encoder/v2'+i.to_bytes(2,'big')+message).digest(size),'big')&((1<<b)-1)
        if r<c:return unrank(r,n,s),i+1
    raise ValueError('sampling exhausted')

if __name__=='__main__':
    checks=0
    for n in range(2,6):
        for s in range(1,9):
            expected={v for v in product(range(s+1),repeat=n) if sum(v)==s}
            actual={unrank(r,n,s) for r in range(comb(s+n-1,n-1))}
            assert actual==expected;checks+=len(actual)
    print('exhaustive vectors',checks)
    for bits,n in [(256,56),(384,100),(512,154)]:
        attempts=[]; first=[]
        for j in range(1000):
            v,a=sample(j.to_bytes(4,'big'),n,512);assert sum(v)==512 and len(v)==n
            attempts.append(a);first.append(v[0])
        print(bits,'samples',len(attempts),'mean draws',sum(attempts)/len(attempts),'max draws',max(attempts),'first digit max',max(first))
