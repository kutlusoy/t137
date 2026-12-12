"""Seeded compact opening for fixed 64-byte inputs."""
from shared_keccak import mask_stream, evaluate
from compact import expand
from replay import replay, canonical_input
import secrets


def initial(i, words):
    if i not in range(3) or len(words)!=8:
        raise ValueError('Invalid input share')
    padding=[0]*17
    if i==2:
        padding[0]=31
        padding[8]=1<<63
    return tuple(words)+tuple(padding)


def encode(i, u, v, seeds):
    j=(i+1)%3
    if not canonical_input(i,u) or not canonical_input(j,v):
        raise ValueError('Noncanonical input')
    return (tuple(u[:8]),tuple(v[:8]),seeds[i],seeds[j],
            tuple(n for k in range(24) for n in v[50+50*k:75+50*k]))


def decode(i, opening):
    a,b,s,t,states=opening
    if len(states)!=600:
        raise ValueError('Invalid states')
    j=(i+1)%3
    r=list(mask_stream(s,i))
    q=list(mask_stream(t,j))
    neighbor=list(initial(j,b))
    for k in range(24):
        neighbor.extend(q[25*k:25*k+25])
        neighbor.extend(states[25*k:25*k+25])
    u=expand(i,initial(i,a)+tuple(r),neighbor)
    return u,tuple(neighbor)


def test():
    for _ in range(10):
        seeds=tuple(secrets.token_bytes(32) for i in range(3))
        views,_=evaluate(secrets.token_bytes(64),record=True,mask_seeds=seeds)
        for i in range(3):
            j=(i+1)%3
            o=encode(i,views[i],views[j],seeds)
            assert decode(i,o)==(views[i],views[j])
            assert replay(i,*decode(i,o),fixed_input=True)
    print('30 seeded opening round trips passed')


if __name__=='__main__':
    test()
