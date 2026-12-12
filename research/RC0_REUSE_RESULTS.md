# RC0 conditional chain reuse results

CI run: https://github.com/kutlusoy/t137/actions/runs/48969062830

10,000 target digests per stage. Verified forgeries for 1, 2, 4, 8, 16, 32 distinct signed digests under one chain key: 0, 0, 0, 435, 3740, 7880 respectively. One deterministic experiment; not a statistical security bound.

This is not a full RC0 forgery. In RC0, a given chain address normally authenticates the same deterministic forest root or lower hypertree root. Repeated signing of that root produces identical chain values. The experiment deliberately violates that invariant. Analyze whether an attacker can induce different roots at one address, and investigate FORS secret coverage separately. Preserve the negative component result without claiming a break of the full scheme.
