"""Replay one adjacent pair of recorded Keccak party views."""
from shared_keccak import RC, ROT, MASK, rol


def linear(s):
    c = [s[x]^s[x+5]^s[x+10]^s[x+15]^s[x+20] for x in range(5)]
    d = [c[(x-1)%5]^rol(c[(x+1)%5],1) for x in range(5)]
    t = [0]*25
    for x in range(5):
        for y in range(5):
            t[y+5*((2*x+3*y)%5)] = rol(s[x+5*y]^d[x],ROT[x][y])
    return t


def canonical_input(i, view):
    if i not in range(3) or len(view)!=1225:
        return False
    padding=[0]*17
    if i==2:
        padding[0]=31
        padding[8]=1<<63
    return tuple(view[8:25])==tuple(padding)


def replay(i, u, v, fixed_input=False):
    if i not in range(3) or any(len(w)!=1225 or any(not isinstance(n,int) or not 0<=n<=MASK for n in w) for w in (u,v)):
        return False
    j = (i+1)%3
    if fixed_input and not (canonical_input(i,u) and canonical_input(j,v)):
        return False
    a,b = u[:25],v[:25]
    for rnd,rc in enumerate(RC):
        offset = 25+50*rnd
        p,q = linear(a),linear(b)
        expected = []
        for y in range(5):
            for x in range(5):
                k=x+5*y
                l=(x+1)%5+5*y
                m=(x+2)%5+5*y
                h=p[l]^(MASK if i==0 else 0)
                g=q[l]^(MASK if j==0 else 0)
                expected.append(p[k]^(h&p[m])^(h&q[m])^(g&p[m])^u[offset+k]^v[offset+k])
        if i==0:
            expected[0]^=rc
        a,b=u[offset+25:offset+50],v[offset+25:offset+50]
        if tuple(expected)!=tuple(a):
            return False
    return True


if __name__ == '__main__':
    from shared_keccak import evaluate
    for helper in (False,True):
        views,outputs=evaluate(bytes(64),helper,record=True)
        for i in range(3):
            u,v=views[i],views[(i+1)%3]
            assert replay(i,u,v,fixed_input=True)
            bad_padding=list(u)
            bad_padding[8]^=1
            assert not replay(i,bad_padding,v,fixed_input=True)
            bad=list(u)
            bad[50]^=1
            assert not replay(i,bad,v)
    print('6 honest and 6 tampered replay cases passed')
