import random, math, statistics

def paths(nodes,h):
    nodes=set(nodes); count=0
    for _ in range(h):
        count+=sum((i^1) not in nodes for i in nodes)
        nodes={i//2 for i in nodes}
    return count

def experiment():
    rng=random.Random(137)
    for h,k in [(12,16),(16,12),(20,8)]:
        N=1<<h
        counts=[paths(rng.sample(range(N),k),h) for _ in range(1000)]
        # Worst-case exposed union after 16 signatures, fixed independent target.
        u=min(16*k,N)
        logp=math.log2(math.comb(u,k))-math.log2(math.comb(N,k))
        print(h,k,statistics.mean(counts),max(counts),logp,[round(w*(k+statistics.mean(counts))) for w in (32,48,64)])
if __name__=='__main__': experiment()
