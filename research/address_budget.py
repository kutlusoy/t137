from math import sqrt, log, expm1
for h in (45,50,55,60,65):
    q=2**20
    print(h,16*(311+h),sqrt(2*log(2))*2**(h/2),-expm1(-q*(q-1)/2**(h+1)))
# Independent uniform address model, not a forgery bound.
