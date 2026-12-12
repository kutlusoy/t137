"""Packed three-party Keccak evaluation; not a proof system."""
import hashlib
import secrets

MASK = (1 << 64) - 1
RC = (0x1,0x8082,0x800000000000808a,0x8000000080008000,0x808b,0x80000001,0x8000000080008081,0x8000000000008009,0x8a,0x88,0x80008009,0x8000000a,0x8000808b,0x800000000000008b,0x8000000000008089,0x8000000000008003,0x8000000000008002,0x8000000000000080,0x800a,0x800000008000000a,0x8000000080008081,0x8000000000008080,0x80000001,0x8000000080008008)
ROT = ((0,36,3,41,18),(1,44,10,45,2),(62,6,43,15,61),(28,55,25,21,56),(27,20,39,8,14))


def rol(v, n):
    return ((v << n) | (v >> (64-n))) & MASK


def mask_stream(seed, party):
    if len(seed)!=32 or party not in range(3):
        raise ValueError('Invalid mask seed')
    raw=hashlib.shake_256(b'T137/masks/v1'+bytes([party])+seed).digest(4800)
    return iter(int.from_bytes(raw[i:i+8],'little') for i in range(0,4800,8))


def evaluate(data, helper=False, record=False, mask_seeds=None):
    if mask_seeds is not None:
        if len(mask_seeds)!=3 or len(set(mask_seeds))!=3:
            raise ValueError('Expected three distinct seeds')
        streams=[mask_stream(s,i) for i,s in enumerate(mask_seeds)]
    views = [[], [], []]
    if helper and mask_seeds is None:
        raw = secrets.token_bytes(1800 * 8)
        masks = iter(int.from_bytes(raw[i:i+8], 'little') for i in range(0, len(raw), 8))
    if len(data) > 135:
        raise ValueError('Single absorption block only')
    p = bytearray(200)
    p[:len(data)] = data
    p[len(data)] = 31
    p[135] |= 128
    a = [[], [], []]
    for i in range(25):
        u, v = (secrets.randbits(64), secrets.randbits(64)) if i*8 < len(data) else (0, 0)
        a[0].append(u)
        a[1].append(v)
        a[2].append(u ^ v ^ int.from_bytes(p[8*i:8*i+8], 'little'))
    if record:
        for i in range(3):
            views[i].extend(a[i])
    for rc in RC:
        b = []
        for s in a:
            c = [s[x]^s[x+5]^s[x+10]^s[x+15]^s[x+20] for x in range(5)]
            d = [c[(x-1)%5]^rol(c[(x+1)%5],1) for x in range(5)]
            t = [0]*25
            for x in range(5):
                for y in range(5):
                    t[y+5*((2*x+3*y)%5)] = rol(s[x+5*y]^d[x],ROT[x][y])
            b.append(t)
        for y in range(5):
            for x in range(5):
                k = x+5*y
                u = [s[(x+1)%5+5*y] for s in b]
                u[0] ^= MASK
                v = [s[(x+2)%5+5*y] for s in b]
                r = [next(streams[i]) if mask_seeds is not None else next(masks) if helper else secrets.randbits(64) for i in range(3)]
                for i in range(3):
                    j = (i+1)%3
                    if record:
                        views[i].append(r[i])
                    a[i][k] = b[i][k]^ (u[i]&v[i]) ^ (u[i]&v[j]) ^ (u[j]&v[i]) ^ r[i]^r[j]
        a[0][0] ^= rc
        if record:
            for i in range(3):
                views[i].extend(a[i])
    if record:
        return tuple(tuple(v) for v in views), tuple(tuple(s[:8]) for s in a)
    return b''.join((a[0][i]^a[1][i]^a[2][i]).to_bytes(8,'little') for i in range(8))


if __name__ == '__main__':
    for n in range(136):
        data = bytes(range(n))
        for helper in (False, True):
            assert evaluate(data, helper) == hashlib.shake_256(data).digest(64), (n, helper)
    print('136 shared SHAKE256 comparisons passed')
