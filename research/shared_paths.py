import random

def paths(indices,h):
    nodes=set(indices); count=0
    for _ in range(h):
        count+=sum((i^1) not in nodes for i in nodes)
        nodes={i//2 for i in nodes}
    return count

def experiment():
    rng=random.Random(137)
    for a,k in [(8,32),(12,16),(16,12),(17,8)]:
        h=a+(k-1).bit_length()
        counts=[paths([j*(1<<a)+rng.randrange(1<<a) for j in range(k)],h) for _ in range(1000)]
        assert all(c==a*k+paths(range(k),h-a) for c in counts)
        print(a,k,min(counts),max(counts),[w*(k+counts[0]) for w in (32,48,64)])

if __name__=='__main__': experiment()

# Local Python execution, 4000 cases:
# 8 32 256 256 [9216, 13824, 18432]
# 12 16 192 192 [6656, 9984, 13312]
# 16 12 193 193 [6560, 9840, 13120]
# 17 8 136 136 [4608, 6912, 9216]
# One leaf per disjoint subtree. No sharing below subtree roots.
# Component sizes only, no security claim.
