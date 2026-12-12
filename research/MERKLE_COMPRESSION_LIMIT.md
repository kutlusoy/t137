# Merkle authentication path constraints

For the current single-path-per-layer hypertree, ordinary binary authentication paths require h*n bytes. At h=60, widths 16, 24 and 32 require 960, 1440 and 1920 bytes respectively. Multiproofs share nodes only when authenticating multiple leaves within the same tree; independent hypertree layers do not provide such sharing. Independent FORS trees likewise cannot share internal nodes without changing the construction. Truncating sibling hashes changes the security model. Reconstructing siblings requires additional information or computation; a root alone does not provide them.

No universal compression impossibility is claimed. Next evaluate shared-tree FORS multiproofs with explicit coverage and worst-case serialized size. Preserve the existing candidate as a baseline.
