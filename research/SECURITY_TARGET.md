# Security target

Research target: 128-bit post-quantum forgery resistance, subject to a formal security model. Evaluate signing query budgets 2^20, 2^32 and 2^40. These are analysis budgets, not enforced usage limits.

For independent uniform h-bit addresses and q=2^e signing queries, the classical probability of any repeated address is bounded by q*(q-1)/2^(h+1). Requiring this bound to be at most 2^-256 gives the sufficient condition h >= 2*e+255.

| e | h | Direct path plus one element, n=32/48/64 bytes |
|---:|---:|---:|
|20|295|9472 / 14208 / 18944|
|32|319|10240 / 15360 / 20480|
|40|335|10752 / 16128 / 21504|

This is a deliberately conservative classical collision-avoidance criterion, not a quantum security proof or a necessary condition. FORS can tolerate some address reuse; the next analysis must bound adaptive forgery with repeated addresses, quantum queries and multi-target attacks. Do not equate classical collision probability with quantum forgery complexity. No production parameter set selected.
