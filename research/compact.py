"""Compact adjacent opening: reconstruct the checked party's states."""
from replay import linear
from shared_keccak import RC, MASK


def compact(u):
    if len(u)!=1225:
        raise ValueError('Invalid view length')
    return tuple(u[:25])+tuple(n for rnd in range(24) for n in u[25+50*rnd:50+50*rnd])


def expand(i, short, neighbor):
    if i not in range(3) or len(short)!=625 or len(neighbor)!=1225:
        raise ValueError('Invalid opening')
    if any(type(n)!=int or not 0<=n<=MASK for w in (short,neighbor) for n in w):
        raise ValueError('Invalid word')
    j=(i+1)%3
    a,b=short[:25],neighbor[:25]
    result=list(a)
    for rnd,rc in enumerate(RC):
        o=25+50*rnd
        r=short[25+25*rnd:50+25*rnd]
        p,q=linear(a),linear(b)
        a=[]
        for y in range(5):
            for x in range(5):
                k=x+5*y
                l=(x+1)%5+5*y
                m=(x+2)%5+5*y
                h=p[l]^(MASK if i==0 else 0)
                g=q[l]^(MASK if j==0 else 0)
                a.append(p[k]^(h&p[m])^(h&q[m])^(g&p[m])^r[k]^neighbor[o+k])
        if i==0:
            a[0]^=rc
        result.extend(r)
        result.extend(a)
        b=neighbor[o+25:o+50]
    return tuple(result)


if __name__=='__main__':
    from shared_keccak import evaluate
    from replay import replay
    for helper in (False,True):
        views,_=evaluate(bytes(64),helper,record=True)
        for i in range(3):
            u,v=views[i],views[(i+1)%3]
            assert expand(i,compact(u),v)==u
            assert replay(i,expand(i,compact(u),v),v)
    print('6 compact opening round trips passed')
