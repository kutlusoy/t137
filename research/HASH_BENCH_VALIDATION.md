# Native hash benchmark replication

2026-12-12. AMD EPYC 9V74, OpenSSL 3.5.5, C99 -O3. Three runs, 500000 operations per algorithm per run, 65-byte input and 32-byte output. CPU time measured with clock().

| Run | SHA-256 ns | SHAKE256 ns |
|---|---:|---:|
| 1 | 310.9 | 598.2 |
| 2 | 278.3 | 559.3 |
| 3 | 290.1 | 595.3 |
| Mean | 293.1 | 584.3 |

Executed in the local research container using the hash_bench.c loop with an added allocation check and explicit return. SHA-256 remains the provisional authentication backend on this platform. This is a microbenchmark, not a complete verifier measurement or a security comparison. ARM performance and end-to-end verification remain unmeasured.
