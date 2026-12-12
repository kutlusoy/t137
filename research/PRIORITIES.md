# Research priorities

Security is a mandatory acceptance gate, not a performance tradeoff. Target construction-specific post-quantum security at the intended 128-bit level, with explicit assumptions and exposure bounds.

Among candidates satisfying the security gate, prioritize:

1. Verification speed, deterministic worst-case work and bounded memory.
2. Compact signatures and public keys.
3. Key generation cost.
4. Signing speed.

Prefer moving computation from verifier to signer when this preserves security, statelessness and portability. Measure valid and malformed input verification, worst-case hash calls, memory, and serialized size. Reject unbounded verifier loops and attacker-controlled resource budgets. Temporary helper state must not introduce persistent state or new security assumptions.

The SHRINCS+ record is a reference, not a mandatory size threshold. These priorities supersede earlier conflicting performance targets.
