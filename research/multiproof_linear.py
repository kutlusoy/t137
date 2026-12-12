import hashlib

def parent(a,b):
    return hashlib.sha256(b'\x01'+a+b).digest()

def verify(root,height,leaves,proof):
    if type(root)!=bytes or len(root)!=32 or type(height)!=int or not 1<=height<=20 or not 1<=len(leaves)<=64 or len(proof)>height*len(leaves): return False,0
    if any(type(i)!=int or not 0<=i<1<<height or type(v)!=bytes or len(v)!=32 for i,v in leaves): return False,0
    if any(leaves[i][0]>=leaves[i+1][0] for i in range(len(leaves)-1)): return False,0
    if any(type(v)!=bytes or len(v)!=32 for v in proof): return False,0
    s=list(leaves); pos=0; calls=0
    for _ in range(height):
        t=[]; k=0
        while k<len(s):
            i,a=s[k]; k+=1
            if not i&1 and k<len(s) and s[k][0]==i+1:
                b=s[k][1]; k+=1
            else:
                if pos==len(proof): return False,calls
                b=proof[pos]; pos+=1
            t.append((i//2,parent(b,a) if i&1 else parent(a,b))); calls+=1
        s=t
    return pos==len(proof) and s[0][1]==root,calls
