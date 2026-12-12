const rows=[];
for(let a=8;a<=20;a++)for(let k=1;k<=30;k++){
 const size=16*(1+170+60+k*(a+1));
 if(size>=6000)continue;
 rows.push({a,k,size,b1:a*k,b16:-k*Math.log2(-Math.expm1(16*Math.log1p(-(2**-a)))),leaves:k*2**a});
}
console.log(rows.filter(x=>x.leaves<=81920).sort((a,b)=>b.b16-a.b16).slice(0,5));
console.log(rows.sort((a,b)=>b.b16-a.b16).slice(0,5));
// Fixed-address coverage model only, not a security bound.
