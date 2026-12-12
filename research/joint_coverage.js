const q=2**20;
for(const [h,a,k] of [[45,12,12],[50,13,10],[60,13,10],[60,19,7],[70,13,9],[80,12,9],[90,13,8]]){
 const u=2**(-h);
 let logP=q*Math.log1p(-u);
 let total=0;
 for(let r=1;r<=32;r++){
  logP+=Math.log(q-r+1)-Math.log(r)+Math.log(u)-Math.log1p(-u);
  total+=Math.exp(logP+k*Math.log(-Math.expm1(r*Math.log1p(-(2**(-a))))));
 }
 console.log({h,a,k,exponent:-Math.log2(total)});
}
// Binomial occupancy, independent uniform target, sum truncated at r=32.
// Not an adaptive or quantum forgery bound. No hash inversion modeled.
