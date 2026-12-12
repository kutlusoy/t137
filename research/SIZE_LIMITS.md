# Proof Size Limits

The current compact opening estimate is 5264 bytes before commitments and output data. Under an assumed independent classical soundness error of 2/3 per round, 219 rounds are needed for a bound below 2^-128, giving 1152816 bytes before overhead. This is a conditional estimate, not a proven soundness bound for T137. Quantum soundness remains open.

The 64-128 byte signature target is not demonstrated. Do not reduce rounds or hash security to meet it. Compare alternative hash-based proof architectures and established hash-based signatures. Retain the current implementation as an experimental baseline.

Ancilla helpers must preserve the relation and canonical outputs. Measure end-to-end signing, verification, memory and serialized proof size. Fresh independent masks and seeds are required. No persistent secret helper state.

Before further compression, validate fixed input padding, commitments, output binding, challenge generation and adversarial tests. Existing unverified benchmark claims require reproduction.
