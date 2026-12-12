"""Component size matrix; no security equivalence implied."""
from exact_bound import minimum_chains

if __name__ == '__main__':
    for bits in (256,384,512):
        n = minimum_chains(bits,512)
        print(bits,n,[n*w for w in (32,48,64)])

# Independently executed using math.comb:
# 256 56 [1792, 2688, 3584]
# 384 100 [3200, 4800, 6400]
# 512 154 [4928, 7392, 9856]
# Message binding and chain security require separate reductions.
# Authentication and encoding costs are excluded.
