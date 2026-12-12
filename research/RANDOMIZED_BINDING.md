# Randomized message binding

Investigate a domain-separated digest of the suite identifier, public key, fresh signer randomness and canonical message. The randomness is public and transmitted with the signature. A verifier must bind the same fields and reject noncanonical encodings.

Compare 256, 384 and 512-bit digest outputs independently of chain width. Randomization alone does not establish a stronger security level: adaptive chosen-message attacks, attacker-selected randomness in forgeries, multi-target effects and quantum queries require analysis. Do not truncate a digest merely to claim stronger security at smaller size.

The exact constant-sum bounds were rerun locally using math.comb. At budgets 128, 256, 512 the minimum chain counts are respectively 134,79,56 for 256 bits; 325,153,100 for 384 bits; and 711,262,154 for 512 bits.

Next implement a domain-separated binding experiment and compare against a deterministic baseline. No complete signature or security reduction is established.
