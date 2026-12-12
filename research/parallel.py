"""Global challenge derivation for experimental parallel proof rounds."""
import hashlib
from transcript import words

MAX_ROUNDS = 512

def challenges(pk, message, rounds):
    if len(pk)!=64 or len(message)!=32 or not 1<=len(rounds)<=MAX_ROUNDS:
        raise ValueError('Invalid statement')
    h=hashlib.shake_256(b'T137/parallel/v1'+pk+message+len(rounds).to_bytes(2,'big'))
    for commits, outputs in rounds:
        if len(commits)!=3 or any(len(c)!=32 for c in commits) or len(outputs)!=3:
            raise ValueError('Invalid round')
        h.update(b''.join(commits))
        h.update(b''.join(words(o,8) for o in outputs))
    # Fixed work bound; reject the negligible exhaustion event.
    result=tuple(b%3 for b in h.digest(2*len(rounds)+64) if b<255)
    if len(result)<len(rounds):
        raise ValueError('Challenge exhaustion')
    return result[:len(rounds)]
