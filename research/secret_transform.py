import hashlib

def H(tag,x,w):
    return hashlib.shake_256(tag+x).digest(w)

def experiment():
    p=257
    for w in (32,48,64):
        base=set(); dynamic=set(); pairs=0
        for s in range(p):
            b=s.to_bytes(2,'big')
            a=1+int.from_bytes(H(b'curve',b,2),'big')%256
            y=(a*s)%p
            base.add(H(b'key',b,w))
            dynamic.add(H(b'key',y.to_bytes(2,'big'),w))
            pairs+=1
        print(w,pairs,len(base),len(dynamic))
if __name__=='__main__': experiment()

# Actual local Python output:
# 32 257 257 164
# 48 257 257 164
# 64 257 257 164
# Toy counterexample, not an estimate of production entropy loss.
# Individual invertibility does not imply global injectivity when
# the transformation parameters depend on the input secret.
# Preserve the original secret in the commitment input if testing
# such preprocessing; this alone does not establish a security gain.
