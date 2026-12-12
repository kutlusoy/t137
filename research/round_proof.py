"""Experimental single-round proof; not a secure signature."""
import hashlib
import secrets
from shared_keccak import evaluate
from seeded_opening import encode, decode
from replay import canonical_input
from transcript import commitment, challenge, words


def prove(seed, message):
    if len(seed)!=64 or len(message)!=32:
        raise ValueError('Invalid input')
    pk=hashlib.shake_256(seed).digest(64)
    seeds=tuple(secrets.token_bytes(32) for _ in range(3))
    salts=tuple(secrets.token_bytes(32) for _ in range(3))
    views,outputs=evaluate(seed,record=True,mask_seeds=seeds)
    commits=tuple(commitment(i,views[i],outputs,salts[i]) for i in range(3))
    i=challenge(pk,message,commits,outputs)
    j=(i+1)%3
    return pk,(commits,outputs,encode(i,views[i],views[j],seeds),salts[i],salts[j])


def verify(pk,message,proof):
    try:
        commits,outputs,opening,s,t=proof
        i=challenge(pk,message,commits,outputs)
        j=(i+1)%3
        u,v=decode(i,opening)
        if not (canonical_input(i,u) and canonical_input(j,v)):
            return False
        if tuple(u[-25:-17])!=tuple(outputs[i]) or tuple(v[-25:-17])!=tuple(outputs[j]):
            return False
        if words(tuple(a^b^c for a,b,c in zip(*outputs)),8)!=pk:
            return False
        return commitment(i,u,outputs,s)==commits[i] and commitment(j,v,outputs,t)==commits[j]
    except (ValueError,TypeError,IndexError,OverflowError,AttributeError):
        return False


if __name__=='__main__':
    for _ in range(10):
        message=secrets.token_bytes(32)
        pk,p=prove(secrets.token_bytes(64),message)
        assert verify(pk,message,p)
        c,o,a,s,t=p
        assert not verify(pk,message,(c,o,a,bytes([s[0]^1])+s[1:],t))
    print('10 honest and 10 modified salt cases passed')
