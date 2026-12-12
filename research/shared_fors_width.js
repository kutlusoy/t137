for(const h of [13,16,17,18,19,20]){
 const k=10;
 if(k>2**h)continue;
 const nodes=2+Array.from({length:h-1},(_,i)=>Math.min(k,2**(i+1))).reduce((a,b)=>a+b,0)-k;
 const logChoose=(n,k)=>Array.from({length:k},(_,i)=>Math.log2((n-i)/(k-i))).reduce((a,b)=>a+b,0);
 console.log({h,k,nodes,bytes:32*(nodes+k),coverageBits:logChoose(2**h,k)-logChoose(160,k)});
}
// Uniform distinct target subset; at most 160 disclosed leaves after 16 signatures.
// Coverage exponent is conditional on a fixed address, not a security bound.
