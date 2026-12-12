# Revised size target analysis

Locally evaluated integer arithmetic for the existing toy forest hypertree, excluding randomness and metadata. Two Winternitz layers, total outer height 4, forest 72 elements. Entries are bytes / conservative maximum chain hashes.

| Element bytes | Base 16 | Base 32 | Base 64 | Base 256 |
|---|---:|---:|---:|---:|
|32|6720 / 2010|5952 / 3410|5312 / 5670|4608 / 17340|
|48|13152 / 2970|11328 / 4960|9984 / 8316|8448 / 25500|
|64|21632 / 3930|18432 / 6572|16256 / 11214|13312 / 33660|

Base 32 is the lowest-work candidate among the listed bases below 6000 bytes at width 32, but only for the insecure toy configuration. No production parameter set or security claim follows. Next establish a many-time security target and realistic address and forest parameters before optimizing encoding. All widths remain research candidates. Include nonce and metadata in future complete size accounting.
