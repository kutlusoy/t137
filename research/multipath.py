"""Authentication node counts only; no signature security claim."""
import random
import statistics

def nodes(indices, height):
    s=set(indices)
    if not s or min(s)<0 or max(s)>=1<<height:
        raise ValueError('Invalid leaves')
    n=0
    for _ in range(height):
        n+=sum((x^1) not in s for x in s)
        s={x//2 for x in s}
    return n

if __name__=='__main__':
    r=random.Random(137)
    for h,k in [(8,16),(12,16),(16,16),(16,32)]:
        a=[nodes(r.sample(range(1<<h),k),h) for _ in range(1000)]
        print(h,k,statistics.mean(a),h*k,round(100*(1-statistics.mean(a)/(h*k)),2))

# Research target: 2800-4000 bytes, not a mandatory record.
# Preserve explicit security and verification budgets.
# Measured node-count means: 52.625, 114.904, 178.399, 324.267.
