"""Conditional root binding test with forced selection."""
import t137_suite_v4 as rc
from unittest.mock import patch

def run():
    seed=bytes(range(32))
    pk=rc.key(seed)
    signatures=[]
    for j in (0,1):
        with patch.object(rc,'select',return_value=(12345,[j]*rc.K)):
            sig=rc.sign(seed,bytes([j]),pk)
            assert rc.verify(pk,bytes([j]),sig)
            signatures.append(sig)
    a,b=signatures
    offset=rc.N*(1+rc.K*(rc.A+1))
    assert a[rc.N:offset]!=b[rc.N:offset]
    assert a[offset:]==b[offset:]
    print('Forced address reuse: distinct FORS openings, identical hypertree signatures')
    print('Conditional test only; selection function mocked')

if __name__=='__main__':
    run()
