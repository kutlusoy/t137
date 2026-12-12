import hashlib

WIDTHS = (32, 48, 64)

def bind(pk, nonce, message, width):
    if width not in WIDTHS or len(pk) not in WIDTHS or len(nonce) != len(pk) or len(message) > 1048576:
        raise ValueError('Invalid binding input')
    return hashlib.shake_256(b'T137/binding/v1' + bytes([len(pk), width]) + pk + nonce + len(message).to_bytes(4, 'big') + message).digest(width)

if __name__ == '__main__':
    import random
    r = random.Random(137)
    checks = 0
    for w in WIDTHS:
        for d in WIDTHS:
            for _ in range(100):
                p,n,m = r.randbytes(w),r.randbytes(w),r.randbytes(64)
                x = bind(p,n,m,d)
                assert len(x)==d and x==bind(p,n,m,d)
                for i in range(3):
                    a=[p,n,m]; a[i]=bytes([a[i][0]^1])+a[i][1:]
                    assert x!=bind(*a,d)
                    checks+=1
                checks+=1
    print(checks, 'checks passed')
