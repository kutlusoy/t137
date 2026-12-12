"""Run with python rc0_test.py; experimental candidate only."""
import t137_suite_v4 as rc
from hashlib import sha256
from unittest.mock import patch
from time import perf_counter
import json

def run():
    seed=bytes(range(32))
    msg=b'T137 RC0 review vector'
    entropy=bytes(range(16))
    t=perf_counter()
    pk=rc.key(seed)
    key_seconds=perf_counter()-t
    with patch.object(rc,'token_bytes',return_value=entropy):
        t=perf_counter()
        sig=rc.sign(seed,msg,pk)
        sign_seconds=perf_counter()-t
    assert len(pk)==32 and len(sig)==5936
    t=perf_counter()
    assert rc.verify(pk,msg,sig)
    verify_seconds=perf_counter()-t
    assert not rc.verify(pk,msg+b'x',sig)
    for length in (0,15,5935,5937):
        assert not rc.verify(pk,msg,(sig+b'x')[:length])
    for i in range(len(pk)):
        bad=bytearray(pk);bad[i]^=1
        assert not rc.verify(bytes(bad),msg,sig)
    for i in range(0,len(sig),16):
        bad=bytearray(sig);bad[i]^=1
        assert not rc.verify(pk,msg,bytes(bad))
    print(json.dumps(dict(seed=seed.hex(),message=msg.hex(),entropy=entropy.hex(),public_key=pk.hex(),signature=sig.hex(),signature_sha256=sha256(sig).hexdigest(),key_seconds=key_seconds,sign_seconds=sign_seconds,verify_seconds=verify_seconds),indent=2))

if __name__=='__main__':
    run()
