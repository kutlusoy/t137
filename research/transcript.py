"""Bind canonical party views and public outputs before challenge."""
import hashlib
from shared_keccak import MASK

def words(values, count):
    if len(values)!=count or any(type(v)!=int or not 0<=v<=MASK for v in values):
        raise ValueError('Invalid words')
    return b''.join(v.to_bytes(8,'little') for v in values)

def commitment(i, view, outputs, salt):
    if i not in range(3) or len(salt)!=32 or len(outputs)!=3:
        raise ValueError('Invalid commitment input')
    return hashlib.sha3_256(b'T137/view/v1'+bytes([i])+salt+
        b''.join(words(o,8) for o in outputs)+words(view,1225)).digest()

def challenge(pk, message_digest, commitments, outputs):
    if len(pk)!=64 or len(message_digest)!=32 or len(commitments)!=3 or any(len(c)!=32 for c in commitments) or len(outputs)!=3:
        raise ValueError('Invalid statement')
    h=hashlib.shake_256(b'T137/challenge/v1'+pk+message_digest+
        b''.join(commitments)+b''.join(words(o,8) for o in outputs))
    n=32
    while True:
        for b in h.digest(n)[n-32:n]:
            if b<255:
                return b%3
        n+=32
