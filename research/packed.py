"""Packed Boolean sharing for Keccak chi; not a proof system."""
from random import Random
from time import perf_counter

MASK = (1 << 64) - 1


def packed(x, y, r):
    return tuple((x[i] & y[i]) ^ (x[i] & y[(i+1)%3]) ^ (x[(i+1)%3] & y[i]) ^ r[i] ^ r[(i+1)%3] for i in range(3))


def scalar(x, y, r):
    z = [0, 0, 0]
    for k in range(64):
        p = packed(*(tuple((v >> k) & 1 for v in a) for a in (x,y,r)))
        for i in range(3):
            z[i] |= p[i] << k
    return tuple(z)


def test():
    rng = Random(137)
    cases = [tuple(tuple(rng.getrandbits(64) for _ in range(3)) for _ in range(3)) for _ in range(1000)]
    for x,y,r in cases:
        assert packed(x,y,r) == scalar(x,y,r)
        a,b,c = packed(x,y,r)
        assert a^b^c == (x[0]^x[1]^x[2]) & (y[0]^y[1]^y[2])
    for f in (scalar, packed):
        t = perf_counter()
        for case in cases:
            f(*case)
        print(f.__name__, perf_counter()-t)
    print(len(cases), 'cases passed')


if __name__ == '__main__':
    test()
