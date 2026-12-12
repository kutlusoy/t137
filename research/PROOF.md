# Stateless public proof

## Relation

For a fixed algorithm version and mode, define R(pk, s) = 1 iff core(s, mode) equals pk and s is exactly 64 bytes. The seed is the private witness. The public statement includes the canonical public key, algorithm identifier and transaction digest.

A candidate signature must bind the proof transcript to the entire public statement, including the digest and protocol domain. Merely appending a digest to a proof of R is insufficient. A proof system must support quantum-secure knowledge soundness and the resulting signature must satisfy an appropriate quantum chosen-message unforgeability definition.

## Candidates

- Hash-based MPC-in-the-head: investigate as a transparent reference construction.
- Hash-based transparent algebraic proofs: investigate proof size, field arithmetic, and quantum security assumptions.
- SLH-DSA: established stateless hash-based signature baseline, not a proof of the T137 relation.

## Rejection criteria

Reject direct seed disclosure, reusable authentication secrets, unauthenticated curve paths, digest-independent proofs, persistent signing counters, trusted setup, and reliance on discrete logarithms or lattices.

## Experiment

First encode the hash-only relation. Then encode the polynomial relation using the same proof system and compare constraint count, proof bytes, signing time, verification time and peak memory. Dynamic curves must justify their additional cost. No proof-size or security claim is made before implementation and analysis.

Consensus verification must reject noncanonical encodings and bound all input lengths, iterations and allocations. Production secret-dependent operations must avoid timing and memory-access leakage.

## Status

Specification only. No proof engine or signature implementation yet. The 64–128 byte signature target remains unresolved.
