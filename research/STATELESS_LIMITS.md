# Stateless authentication limits

The constant-sum encoder was independently reproduced in Python against all 1364 vectors for widths 3 and lengths 1 through 5. Sliding-window polynomial coefficients independently confirmed chain counts 66, 53, 45 and 34 for widths 15, 31, 63 and 255 respectively, at 256 message bits.

For independent uniform leaf selection in a tree of height h, the probability of any repeated leaf among q signatures is bounded by q(q-1)/2^(h+1). For q=2^20, h=167 suffices for a classical collision bound below 2^-128. A naive 32-byte-node authentication path then costs 5344 bytes, plus 1088 bytes of one-time signature elements, totaling 6432 bytes before framing. This is a conservative reuse bound, not a quantum security proof. The full tree is also computationally impractical.

Reject naive single-tree random leaf selection as the compact architecture. Next investigate few-time forest authentication and hierarchical trees, with explicit reuse security and computational budgets. No new signature scheme or security claim is established.
