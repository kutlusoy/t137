# T137

Experimental research into dynamic path cryptography (DPC).

## Overview

T137 investigates whether a public cryptographic library can support compact keys and signatures through secret-dependent sequences of mathematical transformations. Rather than relying on a single fixed elliptic curve, the architecture explores deterministic switching between curves and potentially different mathematical families.

Security must not depend on hiding the library, its parameters, or its available transformations.

## Research objectives

- 32-byte private seed and 32-byte public key.
- Target signature size of 64 to 128 bytes.
- Fast key generation, signing, and verification.
- Stateless, deterministic key recovery.
- Secret-dependent transformation paths without explicit path storage.
- Target of 128-bit post-quantum security under clearly stated assumptions.

These are research targets, not demonstrated properties.

## Proposed architecture

A private seed `s` determines a sequence of transformations selected from a public library `L = {F_0, ..., F_k}`. A preliminary model is:

```text
x_0 = H(domain || s)
i_j = PRF(s, encode(j, x_j)) mod (k + 1)
x_(j+1) = F_i_j(x_j)
pk = H(public_key_domain || x_n)
```

All encodings, transformation domains, parameter derivations, and round counts must be specified canonically. Transformations must have compatible input and output representations. The public key commits to the resulting state rather than explicitly encoding the secret path.

A candidate signature would prove knowledge of a seed consistent with the public key and bind that proof to a specific message. A suitable compact proof mechanism remains an open research problem. Generic zero-knowledge proofs may substantially exceed the signature size target.

## Security considerations

Dynamic curve switching alone does not establish post-quantum security. Shor's algorithm remains relevant to elliptic-curve components, and composition does not automatically preserve hardness. The construction must be evaluated against quantum search, algebraic shortcuts, meet-in-the-middle attacks, collisions, forgery, and side-channel leakage from secret-dependent execution.

The eventual signature scheme must establish existential unforgeability under chosen-message attacks, including an appropriate quantum adversary model. Security assumptions and proof-system costs must be explicit. Library size and path count are not substitutes for a security argument.

## Research roadmap

1. Define a canonical mathematical model and threat model.
2. Implement a deterministic transformation engine.
3. Evaluate curve transitions and heterogeneous transformation composition.
4. Analyze entropy, collisions, and structural weaknesses.
5. Investigate compact message-bound proofs of knowledge.
6. Conduct classical and quantum cryptanalysis.
7. Benchmark key sizes, signature sizes, execution time, and memory use against established schemes.
8. Publish reproducible test vectors and seek independent review.

## Status

Early-stage theoretical research. No secure signature construction, security proof, implementation, or performance benchmark is currently claimed. Do not use this proposal to protect real assets or production systems.
