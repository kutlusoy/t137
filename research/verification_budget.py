"""Exact chain capacity under a 512-step verification budget."""
for w in (7,15,31,63):
 a=[1]; best={}
 for n in range(1,181):
  c=[]; s=0
  for j in range(len(a)+w):
   s+=(a[j] if j<len(a) else 0)-(a[j-w-1] if 0<=j-w-1<len(a) else 0); c.append(s)
  a=c
  for b in (256,384,512):
   v=next((i for i,x in enumerate(a) if x>=1<<b),None)
   if v is not None and v<=512 and b not in best: best[b]=(n,v)
 print(w,best)
# Executed results (chains, verification steps):
# 7:  (88,271), (131,406), (176,505)
# 15: (66,442), (104,507), (156,509)
# 31: (57,511), (100,506), (154,511)
# 63: (56,511), (100,505), (154,511)
# Component only; no security proof or complete verification bound.
