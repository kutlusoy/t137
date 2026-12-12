import hashlib

def parent(a,b):
    return hashlib.sha256(b'\x01'+a+b).digest()

def verify(root,height,leaves,proof):
    if not 1<=height<=20 or not 1<=len(leaves)<=64 or len(proof)>height*len(leaves): return False,0
    if any(type(i)!=int or not 0<=i<1<<height or type(v)!=bytes or len(v)!=32 for i,v in leaves): return False,0
    if any(leaves[i][0]>=leaves[i+1][0] for i in range(len(leaves)-1)): return False,0
    if any(type(v)!=bytes or len(v)!=32 for v in proof): return False,0
    s=dict(leaves); pos=0; calls=0
    for _ in range(height):
        t={}
        for i in sorted(s):
            if i//2 in t: continue
            if i^1 in s: b=s[i^1]
            else:
                if pos==len(proof): return False,calls
                b=proof[pos]; pos+=1
            t[i//2]=parent(b,s[i]) if i&1 else parent(s[i],b); calls+=1
        s=t
    return pos==len(proof) and s[0]==root,calls
