"""Demonstrate why the OTS must not be reused."""
from ots import key, sign, verify, positions, chain

def experiment(w):
    seed=bytes(range(64))
    pk=key(seed,w)
    nonce=bytes(w)
    messages=[i.to_bytes(4,'big') for i in range(16)]
    sigs=[sign(seed,pk,nonce,m) for m in messages]
    pos=[positions(pk,nonce,m) for m in messages]
    best=[max(range(len(pos)),key=lambda j:pos[j][i]) for i in range(len(pos[0]))]
    for j in range(16,10016):
        m=j.to_bytes(4,'big')
        target=positions(pk,nonce,m)
        if all(v<=pos[k][i] for i,(v,k) in enumerate(zip(target,best))):
            forged=b''.join(chain(w,i,sigs[k][i*w:(i+1)*w],512-pos[k][i],512-v)
                            for i,(v,k) in enumerate(zip(target,best)))
            assert verify(pk,nonce,m,forged)
            return j-15
    return None

if __name__=='__main__':
    for w in (32,48,64):
        print(w,experiment(w))
