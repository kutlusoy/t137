# Hash width experiment

Reproduced 4000 deterministic multipath simulations using Python random.Random(137). Mean authentication nodes: 52.625, 114.904, 178.399, 324.267 for (height, leaves) = (8,16), (12,16), (16,16), (16,32).

Including revealed leaves, rounded mean byte counts for widths 16/24/32 are respectively 1098/1647/2196, 2094/3142/4189, 3110/4666/6221, 5700/8550/11401.

These are component sizes only. Generic quantum preimage query exponents for ideal n-bit hashes are n/2; generic quantum collision query exponents are n/3. Neither directly establishes signature security. Keep 32 bytes as the conservative experimental baseline; 16 and 24 bytes are comparison parameters pending a construction-specific reduction. Do not equate shorter widths with equivalent security.

Next: implement canonical multiproof verification and analyze adaptive multi-signature exposure before integrating constant-sum encoding. Competitive size is a preference, not a security requirement.
