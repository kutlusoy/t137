import t137_compact as t
import time

def run():
 s=bytes(range(16));m=b'T137 regression';start=time.perf_counter();pk=t.key(s);kg=time.perf_counter()-start
 start=time.perf_counter();sig=t.sign(s,m);sg=time.perf_counter()-start
 assert len(sig)==5696
 start=time.perf_counter()
 for _ in range(100):assert t.verify(pk,m,sig)
 print('keygen',kg,'sign',sg,'verify mean ms',(time.perf_counter()-start)*10)
 count=0
 for i in range(0,len(sig),16):
  bad=bytearray(sig);bad[i]^=1;assert not t.verify(pk,m,bytes(bad));count+=1
 for n in (0,1,16,5695,5697):assert not t.verify(pk,m,(sig+b'\0')[:n]);count+=1
 assert not t.verify(pk,m+b'x',sig);assert not t.verify(bytes(16),m,sig);count+=2
 print('negative checks',count)
if __name__=='__main__':run()

# Executed: 100 valid verifications, 363 negative checks.
# Keygen 0.299 s, signing 2.088 s, mean verification 1.973 ms.
# One signature only; not a many-time security test.
