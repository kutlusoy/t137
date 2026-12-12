"""Exact bounded coefficient sweep for mixed chain lengths."""
B=512
WIDTHS=(7,15,31,63,127,255,512)
def extend(a,w):
    s=0; out=[]
    for j in range(B+1):
        s+=a[j]-(a[j-w-1] if j>w else 0)
        out.append(s)
    return out

def sweep():
    best={}
    for w in WIDTHS:
        a=[1]+[0]*B
        for n in range(1,181):
            a=extend(a,w)
            for bits in (256,384,512):
                v=next((i for i,x in enumerate(a) if x>=1<<bits),None)
                if v is not None and (bits,w) not in best: best[bits,w]=(n,v)
    for bits in (256,384,512):
        print(bits,[(w,best.get((bits,w))) for w in WIDTHS])
    # For fixed n and budget, increasing any chain cap cannot decrease capacity.
    # Caps above B are equivalent for verifier-side encoding.
if __name__=='__main__': sweep()
