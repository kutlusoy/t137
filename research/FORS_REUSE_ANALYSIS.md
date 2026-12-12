# FORS reuse analysis

For k=10 independent trees of 8192 leaves, after r independent uniform disclosures at a fixed address, the probability of coverage of an independent uniform target is p=(1-(1-1/8192)^r)^10. Numerical evaluation using log1p and expm1:

| r | -log2(p) |
|---:|---:|
| 1 | 130.0000 |
| 2 | 120.0009 |
| 4 | 110.0026 |
| 8 | 100.0062 |
| 16 | 90.0132 |
| 32 | 80.0273 |
| 256 | 50.2240 |

This is an average fixed-address coverage probability, not a forgery bound. Public randomizer grinding, adaptive target selection, address occupancy, multi-target attacks, hash inversion and quantum oracle access must be analyzed separately. Dividing these exponents by two is not a security proof. No parameters changed.
