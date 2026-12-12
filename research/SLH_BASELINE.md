# SLH-DSA reference

OpenSSL 3.5.5, SHAKE parameter sets, one signature and ten verification subprocesses per set. Timings include process startup and file I/O.

| Set | Signature bytes | Signing ms | Median verification ms |
|---|---:|---:|---:|
| 128s | 7856 | 819.21 | 5.10 |
| 128f | 17088 | 44.79 | 6.69 |
| 192s | 16224 | 1355.93 | 5.39 |
| 192f | 35664 | 69.93 | 7.92 |
| 256s | 29792 | 1192.22 | 6.07 |
| 256f | 49856 | 134.21 | 7.94 |

All 60 valid verifications succeeded and six wrong-message checks failed verification. The local hypertree demo also passed 96 assertions. These are functional checks, not security validation.

Reproduction: generate a key using openssl genpkey -algorithm SLH-DSA-SHAKE-128s -out sk; export with openssl pkey -in sk -pubout -out pk; sign using openssl pkeyutl -sign -inkey sk -rawin -in m -out sig; verify using openssl pkeyutl -verify -pubin -inkey pk -rawin -in m -sigfile sig. Repeat for each parameter set. Use a monotonic timer.

Prefer compact s sets as reference. Next measure in-process EVP verification and integrate the experimental forest with the addressed hypertree. Do not equate experimental hash widths with standardized security categories.
