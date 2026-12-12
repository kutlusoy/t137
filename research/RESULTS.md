# Initial core experiment

Source: research/core.py, commit 88379e7962152959968cafb73a05f06a88c1ac45. The algorithm was reproduced locally in Python and executed with the same parameters and seed sequence. Timing is a single environment-dependent measurement.

| Mode | Microseconds per operation | Mean flipped bits | Sample collisions |
|---|---:|---:|---:|
| Hash | 25.172 | 255.527 | 0 |
| Polynomial | 127.742 | 255.888 | 0 |

1000 sequential 64-byte seeds per mode, 16 rounds, first seed byte XOR 1 for avalanche testing.

## Zero-seed reference outputs

Hash:

`37c9da909e0966cf7b39fb080b99a0e71b8d93e556051c010daec5915a99c76c3949e89e221af0c6ae853a50cebfd6b15fbea06d49b247e635d65606d506182e`

Polynomial:

`00c7590e789fc2f5b44f76cc9a1b97dca5864ecfa4c824c07213cf6d4d7f77b6aa87dbed696a328c481093aedf931ed09285912cddac1e4435bc9bebd9a416f5`

## Decision

Retain the hash baseline. Polynomial evaluation adds approximately 5.1x runtime in this experiment without demonstrated security benefit. Avalanche and sample collision measurements are not security evidence. Neither candidate is a signature scheme. Prioritize a message-bound public proof of knowledge before expanding the transformation engine. Python implementation is not constant-time.
