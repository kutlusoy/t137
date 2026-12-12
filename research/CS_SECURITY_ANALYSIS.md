# Constant-sum security analysis

For 34 digits in [0,15] with sum 255, the coefficient of x^255 in (1+x+...+x^15)^34 is 1287155674008337910149577743336952677632. This exceeds 2^128. Computed using exact integer dynamic programming in JavaScript.

Distinct equal-sum vectors cannot be coordinatewise ordered. Thus a single disclosed chain vector cannot be transformed into another valid vector using only forward chain steps. This is a combinatorial property, not an EUF-CMA or QROM proof. Multiple distinct signatures at the same address invalidate this simple argument. Chain inversion, collisions and multi-target attacks require separate analysis.

For the current five-layer suite, verification requires exactly 1275 chain steps, 140 FORS leaf and path hashes, 60 hypertree path hashes, five chain compressions, one forest compression and one message selection hash: 1482 SHAKE invocations for a well-formed signature. Message hashing cost depends on message length.

The suite remains experimental. Full runtime validation and a security reduction are outstanding.
