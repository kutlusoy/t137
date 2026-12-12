import hashlib
from itertools import product

def transform(x,a,b,p):
    return (a*x+b)%p

def experiment():
    p=257
    checks=0
    for a,b in product(range(1,17),range(16)):
        outputs=[transform(x,a,b,p) for x in range(p)]
        assert len(set(outputs))==p
        inv=pow(a,-1,p)
        assert all((inv*(y-b))%p==x for x,y in enumerate(outputs))
        checks+=p
    print(checks,'inverse checks passed')
    # Public invertible preprocessing preserves the collision pairs of a hash.
    for w in (32,48,64):
        a,b=13,7
        h=lambda x: hashlib.shake_256(x.to_bytes(2,'big')).digest(w)
        assert {h(x) for x in range(p)}=={h(transform(x,a,b,p)) for x in range(p)}
        print(w,'byte digest: identical image set')
if __name__=='__main__': experiment()
