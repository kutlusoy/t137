"""Leaf-count model, not measured runtime or security proof."""
for heights in ((12,12,12,12,12),(13,12,12,12,11),(13,13,12,12,10),(13,13,13,12,9),(14,13,13,12,8)):
    assert sum(heights)==60
    print(heights,sum(2**h for h in heights),2**heights[-1],16*(311+sum(heights)))
# Balanced heights minimize sum(2**h) by convexity.
# Smaller top tree reduces key generation cost, not total signing cost.
# Counts exclude FORS and repeated root generation.
