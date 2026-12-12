"""Conditional recombination experiment; selection is deliberately mocked."""
import t137_suite_v4 as rc
from unittest.mock import patch

def run():
    seed=bytes(range(32))
    pk=rc.key(seed)
    addr=12345
    signatures=[]
    for j in (0,1):
        with patch.object(rc,'select',return_value=(addr,[j]*rc.K)):
            sig=rc.sign(seed,bytes([j]),pk)
            assert rc.verify(pk,bytes([j]),sig)
            signatures.append(sig)
    block=(rc.A+1)*rc.N
    end=rc.N+rc.K*block
    choices=[i%2 for i in range(rc.K)]
    forged=signatures[0][:rc.N]+b''.join(
        signatures[j][rc.N+i*block:rc.N+(i+1)*block]
        for i,j in enumerate(choices)
    )+signatures[0][end:]
    with patch.object(rc,'select',return_value=(addr,choices)):
        assert rc.verify(pk,b'new message',forged)
    assert not rc.verify(pk,b'new message',forged)
    print('Conditional recombination verified; real selection rejected this target')
    print('No full unmodified-verifier forgery demonstrated')

if __name__=='__main__':
    run()
