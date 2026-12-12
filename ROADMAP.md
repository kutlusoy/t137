# T137 Research Plan

Control what we can. Prove what we claim. Remove what we do not need.

## Constraints

- Hash-based security only; no reliance on elliptic-curve hardness.
- Stateless signing and deterministic recovery from a private seed.
- Secret-dependent dynamic curves.
- Blockchain-first, bounded consensus verification and canonical encoding.
- Portable integer arithmetic; Python reference, portable C99 target.
- Public parameters, no trusted setup, no secret-dependent timing or memory access in production.
- Security before compression and speed. Start with 64-byte seeds and commitments; investigate 32-byte keys and 64–128-byte signatures only if justified.

## Core To-Do

- [ ] Define threat model and mathematical state space.
- [ ] Implement hash-only baseline and dynamic polynomial and curve candidates.
- [ ] Compare reproducible results and investigate structural attacks.
- [ ] Construct a message-bound public proof of knowledge with a fixed public key.
- [ ] Establish stateless unforgeability under quantum chosen-message attacks.
- [ ] Optimize only demonstrated constructions.
- [ ] Compare CA0 (baseline) and CA1 (temporary ancilla helper); retain only measured improvements without changing security assumptions or consensus outputs.
- [ ] Validate portable implementation, resource bounds and consensus integration.

Reorder, repeat or discard experiments according to evidence. Keep negative results. No production use without independent review.

## Immediate experiment

Compare a SHAKE256 chain with a secret-dependent cubic polynomial chain. Neither is a signature scheme. A full elliptic-curve candidate follows only after its transition rules are defined. Avalanche and timing measurements do not establish security.

## Ancilla experiment

Use temporary per-operation helper state to reuse hash prefixes, intermediate values or public precomputations. No persistent signing state, additional secrets, wire data or trusted setup. Secret-dependent helpers must remain private and be cleared in production. Compare latency, peak memory and side-channel exposure. The helper is an optimization, not a security primitive.
