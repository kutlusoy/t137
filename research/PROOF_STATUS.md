# Proof implementation gate

A local toy commitment/opening experiment with 256 rounds, 64-byte commitments, 64-byte salts and one-byte values produced a 33,024-byte transcript. This is not MPC-in-the-head, not zero knowledge, and not a proof of the T137 relation. It provides no signature-size estimate or security evidence. Do not treat it as a candidate signature.

The next implementation must use an actual secret-shared Boolean circuit, committed party views, challenge-dependent openings and verification of consistency and public output. First test a small AND circuit, then a hash preimage relation. Assess quantum soundness and message binding separately before proposing a signature.

Previously recorded core benchmark figures and reference outputs require independent rerunning against the committed source before being treated as validated results.
