"""Conditional same-address reuse experiment, not a full RC0 attack."""
import t137_cs_test as cs
from hashlib import shake_256
import json

def digest(i):
    return shake_256(b'RC0/reuse/test'+i.to_bytes(8,'big')).digest(16)

def run():
    seed=bytes(range(32))
    addr=bytes(32)
    pk=cs.key(seed,addr)
    best=[None]*cs.L
    results=[]
    for q in range(1,33):
        m=digest(q)
        sig=cs.sign(seed,addr,m)
        for i,d in enumerate(cs.encode(m)):
            if best[i] is None or d<best[i][0]:
                best[i]=(d,sig[i*cs.N:(i+1)*cs.N])
        if q not in (1,2,4,8,16,32):
            continue
        hits=0
        for j in range(1000,11000):
            m=digest(j)
            digits=cs.encode(m)
            if all(d>=best[i][0] for i,d in enumerate(digits)):
                forged=b''.join(cs.chain(addr,i,best[i][1],best[i][0],d) for i,d in enumerate(digits))
                assert cs.verify(pk,addr,m,forged)
                hits+=1
        results.append(dict(signatures=q,targets=10000,verified_forgery_count=hits))
    print(json.dumps(results,indent=2))
if __name__=='__main__':
    run()
