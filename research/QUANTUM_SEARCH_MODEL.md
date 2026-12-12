# Quantum search model

For a fixed disclosed signature, searching for a fresh message and public randomizer that reproduce its complete address and FORS selection is a sufficient forgery strategy. In the ideal uniform selection model the matching probability per independent candidate is 2^-(h+k*a). For h=60, a=13, k=10 this is 2^-190. For a database of 2^20 distinct disclosed selections, the matching probability is 2^-170. Ideal amplitude amplification suggests approximately 2^85 coherent predicate evaluations, excluding database access, circuit costs and other overhead. This is an attack model, not a lower bound on security. Other attacks may be cheaper.

A 128-bit internal hash output admits generic target preimage search in approximately 2^64 quantum oracle queries. Whether a particular preimage search yields a full signature forgery depends on the construction and target. NIST security categories are not equivalent to literal quantum query exponents.

No claim of 128-bit quantum security is justified. Next compare wider internal outputs and compact parameter sets, and distinguish literal quantum query targets from standardized security categories.
