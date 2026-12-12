"""Toy three-party proof of an AND relation. Not a signature scheme."""
import hashlib
import secrets


def commit(i, view, outputs):
    return hashlib.sha256(b'T137/toy/view/v1' + bytes([i]) + bytes(outputs) + view).digest()


def prove(x, y):
    if x not in (0, 1) or y not in (0, 1):
        raise ValueError('Expected bits')
    def share(b):
        a, c = secrets.randbits(1), secrets.randbits(1)
        return a, c, a ^ c ^ b
    a, b = share(x), share(y)
    r = tuple(secrets.randbits(1) for _ in range(3))
    z = tuple((a[i]&b[i]) ^ (a[i]&b[(i+1)%3]) ^ (a[(i+1)%3]&b[i]) ^ r[i] ^ r[(i+1)%3] for i in range(3))
    views = tuple(bytes([a[i], b[i], r[i]]) + secrets.token_bytes(32) for i in range(3))
    return tuple(commit(i, v, z) for i,v in enumerate(views)), z, views


def verify(commitments, outputs, target, challenge, openings):
    if challenge not in range(3) or target not in (0,1):
        return False
    if len(commitments)!=3 or len(outputs)!=3 or len(openings)!=2 or any(len(c)!=32 for c in commitments) or any(z not in (0,1) for z in outputs):
        return False
    i, j = challenge, (challenge+1)%3
    u,v = openings
    if any(len(w)!=35 or any(b not in (0,1) for b in w[:3]) for w in openings):
        return False
    if commit(i,u,outputs)!=commitments[i] or commit(j,v,outputs)!=commitments[j]:
        return False
    a,b,r = u[:3]
    c,d,s = v[:3]
    return outputs[i] == ((a&b) ^ (a&d) ^ (c&b) ^ r ^ s) and outputs[0]^outputs[1]^outputs[2] == target


if __name__ == '__main__':
    count=0
    for x in range(2):
        for y in range(2):
            for _ in range(100):
                c,z,v=prove(x,y)
                for i in range(3):
                    o=(v[i],v[(i+1)%3])
                    assert verify(c,z,x&y,i,o)
                    assert not verify(c,z,1^(x&y),i,o)
                    bad=bytes([o[0][0]^1])+o[0][1:]
                    assert not verify(c,z,x&y,i,(bad,o[1]))
                    count+=1
    print(count, 'honest openings and',2*count,'negative tests passed')
    print('Raw transcript bytes:', 3*32+3+1+2*35)
