const rows=[];
for(const w of [16,32,64,256])for(const c of [16,24,32])for(const f of [16,24,32])for(const t of [16,24,32]){
 const target=1n<<BigInt(8*Math.max(f,t));let dp=[1n],L=0;
 while(true){L++;let v=0n;const next=[];for(let j=0;j<dp.length+w-1;j++){v+=(dp[j]||0n)-(dp[j-w]||0n);next.push(v)}dp=next;if(dp[Math.floor((w-1)*L/2)]>=target)break;}
 for(let d=3;d<=7;d++)for(let h=45;h<=75;h+=5)for(let a=10;a<=19;a++)for(let k=7;k<=14;k++){
 if(Math.ceil(h/d)>16||h+k*a>256)continue;
 const size=16+d*L*c+k*(a+1)*f+h*t;
 if(size>=6000)continue;
 rows.push({w,c,f,t,L,d,h,a,k,size,selection:h+k*a,steps:d*Math.ceil(L*(w-1)/2),leaves:d*2**Math.ceil(h/d)+k*2**a});
 }
}
for(const width of [16,24,32])console.log(rows.filter(r=>Math.max(r.c,r.f,r.t)===width&&r.selection>=190).sort((a,b)=>a.steps-b.steps||a.leaves-b.leaves).slice(0,3));
// Size and work model only. Mixed-width construction not implemented; selection exponent is not security.
