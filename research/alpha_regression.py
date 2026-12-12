"""Experimental compatibility test; not a security validation."""
import t137_unequal as a
import t137_streaming_cached_pk as b
from hashlib import sha256
from unittest.mock import patch

def run():
    seed=bytes(range(16))
    msg=b'T137 regression v1'
    nonce=bytes(range(16,32))
    pk=a.key(seed)
    assert pk==b.key(seed)
    with patch.object(a,'token_bytes',return_value=nonce):
        old=a.sign(seed,msg)
    with patch.object(b,'token_bytes',return_value=nonce):
        new=b.sign(seed,msg,pk)
    assert len(new)==5936
    assert old==new
    for module in (a,b):
        assert module.verify(pk,msg,new)
        assert not module.verify(pk,msg+b'x',new)
        assert not module.verify(pk,msg,new[:-1])
        assert not module.verify(pk,msg,new+b'x')
        assert not module.verify(bytes([pk[0]^1])+pk[1:],msg,new)
    try:
        b.sign(seed,msg,bytes([pk[0]^1])+pk[1:])
    except ValueError as exc:
        assert str(exc)=='public key mismatch'
    else:
        raise AssertionError('wrong public key accepted')
    print('pk',pk.hex())
    print('signature sha256',sha256(new).hexdigest())

if __name__=='__main__':
    run()
