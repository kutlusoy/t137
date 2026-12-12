# RC0 root binding

For a fixed master seed and public seed, the FORS address determines all ten secret trees independently of the selected leaves. Each valid opening therefore reconstructs the same forest root. At higher layers, the chain address determines the lower tree whose root is signed. Repeated honest signing at the same chain address consequently signs the same digest and exposes identical chain values.

This invariant concerns honest generation only. Verification accepts adversarially supplied openings. A forged forest opening, target preimage of a compressed chain public key, or forged authentication path may violate the expected binding. The 16-byte root width remains a generic target-preimage bottleneck. No full security reduction follows from the invariant.

Next tests: force identical selection addresses with different FORS leaf indices, compare all chain signature segments, and verify both signatures under the original selection function when possible. A mocked selection test is conditional, not a full attack. Separately test reconstruction from disclosed FORS leaves and quantify address grinding.
