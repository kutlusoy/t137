# Candidate E analysis

Candidate E uses 32-byte chain elements but 16-byte forest and hypertree roots. A target preimage of a 16-byte chain compression can be searched generically by varying a signature chain element and evaluating the remaining chain and compression. If the resulting compressed leaf matches the original leaf, the original authentication path remains valid. This alone changes a signature, not necessarily its message; a full fresh-message forgery requires additional construction steps. Wider chains do not remove the narrow compression bottleneck.

At 2^20 signatures, expected address-colliding pairs are approximately 2^-21 for A (h=60) and 2^-6 for E (h=45). The complete selection widths are 190 and 199 bits respectively. These are model metrics, not security bounds.

Do not promote E on chain width alone. Retain A and E as experimental candidates. Investigate wider authenticated roots and alternative compression structures before implementation.
