"""Exact encoding capacity and chain work, not a security proof."""
def coefficients(n,w):
    a=[1]
    for _ in range(n):
        b=[]
        s=0
        for j in range(len(a)+w):
            s+=(a[j] if j<len(a) else 0)-(a[j-w-1] if 0<=j-w-1<len(a) else 0)
            b.append(s)
        a=b
    return a

if __name__=='__main__':
    for w in (7,15,31):
        for n in (66,80,96,112,128):
            v=next((i for i,x in enumerate(coefficients(n,w)) if x>=2**256),None)
            if v is not None:
                print(w,n,v,n*w-v,n*32,n*48,n*64)
