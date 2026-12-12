from hashlib import shake_256
from streaming_tree import streaming

def parent(l,i,a,b):
    return shake_256(bytes([l])+i.to_bytes(4,'big')+a+b).digest(16)

def run():
    count=0
    for h in range(10):
        leaves=[shake_256(i.to_bytes(4,'big')).digest(16) for i in range(1<<h)]
        v=[leaves]
        for l in range(1,h+1):
            x=v[-1]
            v.append([parent(l,i,x[2*i],x[2*i+1]) for i in range(len(x)//2)])
        for i in range(1<<h):
            assert streaming(iter(leaves),h,i,parent)==(v[-1][0],b''.join(x[(i>>j)^1] for j,x in enumerate(v[:-1])))
            count+=1
    print(count)
if __name__=='__main__':run()
