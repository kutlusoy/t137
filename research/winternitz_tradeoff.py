"""Raw Winternitz sizes and conservative chain-work bounds."""
def parameters(n,b):
 if b<2 or b&(b-1):raise ValueError('base')
 k=b.bit_length()-1
 l=(8*n+k-1)//k
 c=0;p=1
 while p<=l*(b-1):
  p*=b;c+=1
 return l+c,(l+c)*n,(l+c)*(b-1)

if __name__=='__main__':
 for n in (32,48,64):
  for b in (4,8,16,32,64,256):
   print(n,b,*parameters(n,b))
