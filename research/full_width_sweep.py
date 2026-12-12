"""Exact chain capacity sweep; not a signature security estimate."""
for w in (15,31,63):
    a=[1]
    results={b:[] for b in (256,384,512)}
    for n in range(1,161):
        c=[]
        s=0
        for j in range(len(a)+w):
            s+=(a[j] if j<len(a) else 0)-(a[j-w-1] if 0<=j-w-1<len(a) else 0)
            c.append(s)
        a=c
        for b,r in results.items():
            v=next((i for i,x in enumerate(a) if x>=1<<b),None)
            if v is not None:
                r.append((n*b//8,v,n))
    for b,r in results.items():
        print(b,w,r[0],min(r,key=lambda x:x[0]*x[1]))
