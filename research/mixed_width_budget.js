const rows=[];
for(const c of [16,24,32])for(const f of [16,24,32])for(const t of [16,24,32]){
 // Chain messages must accommodate the wider of the forest and tree roots.
 const bits=8*Math.max(f,t);
 let dp=[1n];let L=0;
 while(true){L++;let next=Array(dp.length+15).fill(0n);for(let i=0;i<dp.length;i++)for(let j=0;j<16;j++)next[i+j]+=dp[i];dp=next;if(dp[Math.floor(15*L/2)]>=2n**BigInt(bits))break;}
 const size=16+5*L*c+140*f+60*t;
 rows.push({c,f,t,L,size});
}
console.log(rows.filter(x=>x.size<6000));
console.log(rows.filter(x=>x.c===32||x.f===32||x.t===32).sort((a,b)=>a.size-b.size).slice(0,3));
// Fixed h=60, d=5, k=10, a=13; size model only, no security claim.
