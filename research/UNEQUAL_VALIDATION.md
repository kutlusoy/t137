# Unequal hypertree validation

Locally executed Python smoke test on reconstructed source matching commit 0f946fd. Seed bytes(range(16)), message b'test', random signature nonce.

- Signature: 5936 bytes (asserted).
- Key generation: 0.599857448 s.
- Signing: 15.757878073 s.
- Verification: 0.001829887 s.
- Peak process RSS: 98824 KiB (GNU time).
- Four verification checks passed: valid, wrong message, truncated signature, flipped first byte.

Single run, not a statistical benchmark. RSS includes interpreter and all operations. No security proof. Next: streaming tree traversal and avoid duplicate top-root computation.
