# Direct forest scaling

The direct forest prototype is not a secure many-time signature. With outer height H, k independent inner trees of height a and element width n, its raw signature size is n*(H+k*(a+1)), and full root generation requires 2^H*k*2^a inner leaves.

Calculated for n=32, k=8, a=8:

| H | Bytes | Inner leaves |
|---:|---:|---:|
| 16 | 2816 | 134217728 |
| 20 | 2944 | 2147483648 |
| 24 | 3072 | 34359738368 |
| 32 | 3328 | 8796093022208 |

These are arithmetic results, not runtime benchmarks or security estimates. The direct construction is archived as a negative result. Next use an addressed WOTS+/FORS hypertree reference with deterministic subtree derivation, explicit domain separation and bounded verification. Compare against standardized SLH-DSA before introducing novel compression. Preserve 32, 48 and 64 byte experimental widths without assigning security levels to output widths.
