// Exact integer capacity, no security claim.
for(const b of [16,32,64]){
 let a=[1n];
 for(let l=1;l<=40;l++){
  let c=Array(a.length+b-1).fill(0n);
  for(let i=0;i<a.length;i++)for(let j=0;j<b;j++)c[i+j]+=a[i];
  a=c;
  let s=Math.floor(l*(b-1)/2);
  if(a[s]>=2n**128n){
   console.log(b,l,s,16*(186+5*l),5*(l*(b-1)-s),a[s].toString());
   break;
  }
 }
}
// Reference: https://eprint.iacr.org/2023/850
// Five layers, 45 authentication elements, 140 forest elements, one randomizer.
// Exact capacity is necessary for injective encoding, not a full security proof.
