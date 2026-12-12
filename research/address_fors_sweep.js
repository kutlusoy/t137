const rows=[];
for(let h=45;h<=90;h++)for(let a=8;a<=20;a++)for(let k=1;k<=30;k++){
 const size=16*(171+h+k*(a+1));
 if(size>=6000 || h+k*a>256)continue;
 const b16=-k*Math.log2(-Math.expm1(16*Math.log1p(-(2**-a))));
 rows.push({h,a,k,size,b16,leaves:k*2**a,pairExponent:h-39});
}
for(const h of [45,50,60,70,80,90]){
 const r=rows.filter(x=>x.h===h&&x.leaves<=81920).sort((a,b)=>b.b16-a.b16)[0];
 console.log(r);
}
// Pair exponent approximates expected colliding pairs for 2^20 signatures.
// Coverage is conditional on fixed address; neither metric is a security bound.
// Parameter exploration assumes selection digest expanded to accommodate h+k*a bits.
