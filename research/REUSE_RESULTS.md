# One-time key reuse experiment

Executed the reuse_attack.py algorithm locally against the OTS implementation on 2026-12-12. Fixed seed bytes(range(64)), zero nonce, 16 signatures of consecutive four-byte messages, followed by up to 10000 candidate messages.

| Hash width | First successful forgery attempt |
|---|---:|
| 256 | 82 |
| 384 | 399 |
| 512 | None within 10000 |

Both constructed forgeries passed the verifier. The 512-bit result is not evidence of reuse security. This is a fixed-vector classical experiment, not a statistical estimate or a quantum security analysis. All OTS keys must remain one-time keys. Next evaluate hierarchical authentication and exposure bounds before claiming stateless multi-message security.
