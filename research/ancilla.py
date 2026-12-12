"""Temporary hash-state reuse experiment, not a security primitive."""
import hashlib
import time
import statistics


def absorb(h, p):
    h.update(len(p).to_bytes(4, 'big'))
    h.update(p)


def prefix(seed):
    h = hashlib.shake_256()
    for p in (b'T137/CA/v1', seed):
        absorb(h, p)
    return h


def run(seed, helper):
    base = prefix(seed) if helper else None
    out = []
    for i in range(256):
        h = base.copy() if helper else prefix(seed)
        absorb(h, i.to_bytes(4, 'big'))
        out.append(h.digest(64))
    return out


if __name__ == '__main__':
    seeds = [i.to_bytes(64, 'big') for i in range(32)]
    assert all(run(s, False) == run(s, True) for s in seeds)
    for mode in (False, True):
        times = []
        for _ in range(7):
            t = time.perf_counter()
            for s in seeds:
                run(s, mode)
            times.append((time.perf_counter()-t)/len(seeds)*1e6)
        print(mode, statistics.median(times))
