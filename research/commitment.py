import hashlib
from time import perf_counter


def commitment(s, w, dynamic=False):
    if len(s) != w or w not in (32, 48, 64):
        raise ValueError('Invalid width')
    if dynamic:
        p = (1 << 521) - 1
        a = int.from_bytes(hashlib.shake_256(b'T137/parameter'+s).digest(w), 'big')
        x = int.from_bytes(s, 'big')
        t = (x*x*x+a*x+1) % p
        return hashlib.shake_256(b'T137/dynamic'+s+t.to_bytes(66,'big')).digest(w)
    return hashlib.shake_256(b'T137/plain'+s).digest(w)


if __name__ == '__main__':
    for w in (32,48,64):
        seeds = [i.to_bytes(w,'big') for i in range(10000)]
        for mode in (False,True):
            start=perf_counter()
            outputs=[commitment(s,w,mode) for s in seeds]
            elapsed=perf_counter()-start
            assert len(set(outputs))==len(seeds)
            print(w,mode,len(set(outputs)),round(elapsed*1e6/len(seeds),3))

# Local single-run measurements, microseconds per commitment:
# 32 False 10000 1.111
# 32 True 10000 2.45
# 48 False 10000 1.205
# 48 True 10000 2.256
# 64 False 10000 0.897
# 64 True 10000 2.66
# Sequential low-valued inputs; not a security or verification benchmark.
# SHAKE256 security strength is not increased merely by longer output.
# Keep plain commitment as baseline; polynomial benefit unproven.
