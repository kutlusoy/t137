# Compact stateless reference

Sources:
- https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.205.pdf
- https://github.com/AppliedPQC/pqc-research/blob/main/shrincs-construction.md

The latter describes a stateless SHRINCS component with a 2^40 signing budget, n=16, h=45, d=5, a=13, k=10 and 35 Winternitz chains. This is a research reference, not a standardized parameter set or a claim of equivalent security.

Exact structural arithmetic evaluated in JavaScript:

| h | d | a | k | Chains | Signature bytes | Chain work upper bound |
|---:|---:|---:|---:|---:|---:|---:|
| 63 | 7 | 12 | 14 | 35 | 7856 | 3675 |
| 63 | 7 | 12 | 14 | 32 | 7520 | 3360 |
| 45 | 5 | 13 | 10 | 35 | 5776 | 2625 |
| 45 | 5 | 13 | 10 | 32 | 5536 | 2400 |

The 32-chain rows are hypothetical and exclude any extra encoding metadata or nonce. They are not validated WOTS+C implementations. A bounded constant-sum encoder must either injectively encode all 128-bit messages or explicitly account for grinding and security loss. Do not silently substitute a hash-to-composition map for an injective encoder.

Next compare exact bounded composition capacity and verification cost against the 35-chain reference. Keep EIP-0002 unchanged. No runtime tests performed in this step.
