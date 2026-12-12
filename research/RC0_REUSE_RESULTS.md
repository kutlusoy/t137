# RC0 conditional chain reuse results

CI run: https://github.com/kutlusoy/t137/actions/runs/48969062830

10,000 target digests per stage. Verified forgeries for 1, 2, 4, 8, 16, 32 distinct signed digests under one chain key: 0, 0, 0, 435, 3740, 7880 respectively. One deterministic experiment; not a statistical security bound.

This is not a full RC0 forgery. In RC0, a given chain address normally authenticates the same deterministic forest root or lower hypertree root. Repeated signing of that root produces identical chain values. The experiment deliberately violates that invariant. Analyze whether an attacker can induce different roots at one address, and investigate FORS secret coverage separately. Preserve the negative component result without claiming a break of the full scheme.

## Update: rank derivation fixed

`t137_cs_test.py`'s `encode()` previously treated the raw 16-byte input digest directly as a rank into the capped-composition table. Since the table has 2^129.9 entries and the digest only covers 2^128 of them, the reachable range of early digits was far smaller than the nominal 0..15: an independent review found the first chain's digit could only ever be 0..4 (of 0..15) at this component's parameters. `encode()` now derives the rank by rejection sampling (domain-separated SHAKE256 re-draw on out-of-range rank, see `rank()`), matching the approach already validated in `encoder_review.py`/`cs_encoder.py`. Confirmed: the first digit now reaches the full 0..15 range (max observed 15 over 2,000 samples, vs. a hard ceiling of 4 before).

Re-running this exact experiment after the fix gives, for the same 1, 2, 4, 8, 16, 32 signature counts: 0, 0, 2, 151, 1717, 6334 verified forgeries out of 10,000 targets. This is a substantial reduction (roughly 3x fewer at q=8, q=16, q=32) but not an elimination: a constant-sum encoding's defining property, that all digit vectors sum to the same value, means that given enough same-address signatures the coordinatewise maximum envelope still approaches domination over fresh targets, independent of how uniform the encoding is. This component therefore still requires a hard, enforced bound on signatures per address (the hypertree/FORS address-collision analysis in `SECURITY_TARGET.md` and `forest_reuse_bound.py` already assumes this); the rank fix removes an artificial, implementation-specific weakness on top of that inherent few-time property, it does not replace the need for that bound.
