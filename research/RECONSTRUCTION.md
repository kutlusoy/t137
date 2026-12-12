# Authentication reconstruction

Independent Python evaluation reproduced the fixed-target forest sizes 9216, 7744, 6656, 6240 and 5984 bytes for heights 8, 10, 12, 14 and 16 at q=16.

A public Merkle root alone does not provide missing sibling hashes. Recomputing a sibling subtree of height t requires 2^t leaf values and 2^t-1 internal hashes in the ordinary full-tree construction. This is only an operation count, not a lower bound for all authentication schemes.

Publicly reconstructible secret leaves would defeat ownership security. Temporary helper state may cache public computations but cannot replace unavailable secret authentication information.

Next candidate: shared authentication paths across multiple selected leaves, compared against independent forest paths under identical exposure and security assumptions. No security or signature-size improvement has yet been established.
