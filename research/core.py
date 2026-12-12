"""Experimental state transformations, not a signature scheme."""
import hashlib

P = 2**521 - 1
ROUNDS = 16


def derive(tag, *parts, size=64):
    h = hashlib.shake_256()
    for part in (b'T137/v0', tag, *parts):
        h.update(len(part).to_bytes(4, 'big'))
        h.update(part)
    return h.digest(size)


def core(seed, dynamic=False):
    if len(seed) != 64:
        raise ValueError('Expected a 64-byte seed')
    mode = b'polynomial' if dynamic else b'hash'
    state = derive(b'initial', mode, seed)
    for i in range(ROUNDS):
        index = i.to_bytes(4, 'big')
        if dynamic:
            params = derive(b'parameters', seed, index, state, size=160)
            a = int.from_bytes(params[:80], 'big') % P
            b = int.from_bytes(params[80:], 'big') % P
            x = int.from_bytes(state, 'big')
            y = (pow(x, 3, P) + a*x + b) % P
            state = derive(b'polynomial-round', index, state, y.to_bytes(66, 'big'))
        else:
            state = derive(b'hash-round', index, state)
    return derive(b'commitment', mode, state)


if __name__ == '__main__':
    import time
    for dynamic in (False, True):
        seeds = [i.to_bytes(64, 'big') for i in range(1000)]
        start = time.perf_counter()
        outputs = [core(s, dynamic) for s in seeds]
        elapsed = time.perf_counter() - start
        distances = [(int.from_bytes(o, 'big') ^ int.from_bytes(core(bytes([s[0] ^ 1]) + s[1:], dynamic), 'big')).bit_count() for s, o in zip(seeds, outputs)]
        assert outputs[0] == core(seeds[0], dynamic)
        print('polynomial' if dynamic else 'hash', 'us/op:', elapsed * 1000, 'mean flipped bits:', sum(distances)/len(distances), 'sample collisions:', len(outputs)-len(set(outputs)))
