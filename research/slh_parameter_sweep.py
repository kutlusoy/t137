"""Structural cost model, not a security analysis.
Reference: NIST FIPS 205, Table 2.
"""
def costs(d,b):
 assert 63%d==0 and b>=2 and b&(b-1)==0
 lg=b.bit_length()-1
 l=(128+lg-1)//lg
 c=0;p=1
 while p<=l*(b-1):p*=b;c+=1
 L=l+c
 return L,16*(246+d*L),d*L*(b-1),d*2**(63//d)*L*(b-1)

if __name__=='__main__':
 assert costs(7,16)==(35,7856,3675,1881600)
 for d in (3,7,9):
  for b in (16,32,64,256):
   print(d,b,*costs(d,b))

# Locally evaluated 12 combinations.
# d=3, b=16: 5616 bytes, 1575 verification chain upper bound.
# d=7, b=256: 5952 bytes, 32130 verification chain upper bound.
# Final column counts full subtree WOTS chain work, not runtime.
# Preserve standardized SLH-DSA for EIP-0002.
# Modified parameters are nonstandard and require independent security analysis.
