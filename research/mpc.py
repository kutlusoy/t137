"""Three-party Boolean AND sharing experiment; not a proof system."""
from itertools import product


def and_shares(x, y, r):
    return tuple((x[i] & y[i]) ^ (x[i] & y[(i+1)%3]) ^ (x[(i+1)%3] & y[i]) ^ r[i] ^ r[(i+1)%3] for i in range(3))


def parity(v):
    return v[0] ^ v[1] ^ v[2]


def test():
    cases = 0
    for bits in product(range(2), repeat=9):
        x, y, r = bits[:3], bits[3:6], bits[6:]
        z = and_shares(x, y, r)
        assert parity(z) == (parity(x) & parity(y))
        cases += 1
    print(f'{cases} exhaustive AND-sharing cases passed')


if __name__ == '__main__':
    test()
