# T137 Research Plan

Security before compression and speed.

- Validate the RC0 reference and reproducible test vectors.
- Extend CI across Linux, macOS and Windows.
- Develop a portable C99 implementation after functional validation.
- Measure verification time and memory use against SLH-DSA-128s.
- Evaluate temporary helper state without persistent signing state or additional wire data.
- Obtain independent cryptographic review before production use.

The complete signature target is below 6,000 bytes. Keep negative results and distinguish measurements from estimates.

See [RC0 next steps](research/RC0_NEXT_STEPS.md).
