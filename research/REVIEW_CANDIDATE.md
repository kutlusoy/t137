# T137 review candidate RC0

Reference implementation: `t137_suite_v4.py` at commit `2a7c7e626ec6f896ed7ebda365f8530a92038f9d`, with `t137_cs_test.py` and `streaming_tree.py` from branch init. Experimental only; never use for funds.

Parameters: 32-byte master seed, 32-byte public key (16-byte public seed and 16-byte root), 16-byte internal hash outputs, SHAKE256, hypertree heights (13,13,12,12,10), ten FORS trees of height 13, 34 base-16 chains with sum 255. Signature: 5936 bytes. No persistent signing state.

Review gates:
- Reproduce key generation, signing and verification; publish deterministic vectors and negative tests.
- Audit domain separation, address encoding, seed derivation and public randomizer grinding.
- Analyze constant-sum encoding and chain security, FORS reuse, multi-target attacks and QROM security.
- Measure signing, verification and peak memory independently.
- Compare against standardized SLH-DSA-128s; distinguish NIST category from literal quantum query exponents.

Known limitations: no security reduction, no verified full-suite runtime results for this revision, 128-bit internal outputs, experimental encoder, Python reference not constant-time. Do not claim production readiness or 128-bit quantum security. Freeze parameters for review; alternative candidates remain separate.
