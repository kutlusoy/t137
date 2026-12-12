# Verification-first chain tradeoff

Executed an independent Python sliding-window coefficient calculation for (1+x+...+x^w)^n. For each width, choose the smallest n with central coefficient >= 2^256. Signing sum is floor(n*w/2); verification steps are ceil(n*w/2).

| w | n | Raw bytes (32-byte elements) | Verification steps |
|---:|---:|---:|---:|
| 3 | 131 | 4192 | 197 |
| 7 | 88 | 2816 | 308 |
| 15 | 66 | 2112 | 495 |
| 31 | 53 | 1696 | 822 |
| 63 | 45 | 1440 | 1418 |
| 255 | 34 | 1088 | 4335 |

These are exact combinatorial counts, not measured timings or complete signature sizes. Width 15 is a provisional verification-first candidate; retain width 7 and 31 for comparison. Address binding, public key compression, authentication, and security analysis remain open. Increasing the constant sum shifts chain work from verification to signing but reduces encoding capacity; investigate this next.
