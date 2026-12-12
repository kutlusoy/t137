"""Experimental parallel proof integration; not a secure signature."""
import hashlib
import secrets
from shared_keccak import evaluate
from seeded_opening import encode, decode
from replay import canonical_input
from transcript import commitment, words
from parallel import challenges, MAX_ROUNDS


def prove(seed, message, count):
    if len(seed)!=64 or len(message)!=32 or not 1<=count<=MAX_ROUNDS:
        raise ValueError('Invalid input')
    pk=hashlib.shake_256(seed).digest(64)
    public,private=[],[]
    for _ in range(count):
        seeds=tuple(secrets.token_bytes(32) for _ in range(3))
        salts=tuple(secrets.token_bytes(32) for _ in range(3))
        views,outputs=evaluate(seed,record=True,mask_seeds=seeds)
        commits=tuple(commitment(i,views[i],outputs,salts[i]) for i in range(3))
        public.append((commits,outputs))
        private.append((views,seeds,salts))
    openings=[]
    for i,(views,seeds,salts) in zip(challenges(pk,message,public),private):
        j=(i+1)%3
        openings.append((encode(i,views[i],views[j],seeds),salts[i],salts[j]))
    return pk,(tuple(public),tuple(openings))


def verify(pk,message,proof,count):
    try:
        public,openings=proof
        if not 1<=count<=MAX_ROUNDS or len(public)!=count or len(openings)!=count:
            return False
        for i,(commits,outputs),(opening,s,t) in zip(challenges(pk,message,public),public,openings):
            j=(i+1)%3
            u,v=decode(i,opening)
            if not (canonical_input(i,u) and canonical_input(j,v)):
                return False
            if tuple(u[-25:-17])!=tuple(outputs[i]) or tuple(v[-25:-17])!=tuple(outputs[j]):
                return False
            if words(tuple(a^b^c for a,b,c in zip(*outputs)),8)!=pk:
                return False
            if commitment(i,u,outputs,s)!=commits[i] or commitment(j,v,outputs,t)!=commits[j]:
                return False
        return True
    except (ValueError,TypeError,IndexError,OverflowError,AttributeError):
        return False


if __name__=='__main__':
    msg=bytes(32)
    pk,p=prove(bytes(64),msg,8)
    assert verify(pk,msg,p,8)
    assert not verify(pk,msg,p,7)
    public,openings=p
    o,s,t=openings[0]
    bad=(o,bytes([s[0]^1])+s[1:],t)
    assert not verify(pk,msg,(public,(bad,)+openings[1:]),8)
    print('Parallel integration smoke tests passed')
