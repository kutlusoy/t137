"""Experimental rank spreading; not a security proof."""
def spread(r, capacity, bits=128):
    m = 1 << bits
    if capacity < m or not 0 <= r < m:
        raise ValueError("rank or capacity")
    return r * capacity // m

def recover(rank, capacity, bits=128):
    m = 1 << bits
    if capacity < m or not 0 <= rank < capacity:
        raise ValueError("rank or capacity")
    r = (rank * m + capacity - 1) // capacity
    if r >= m or spread(r, capacity, bits) != rank:
        raise ValueError("unused rank")
    return r

# Adjacent input ranks map to distinct output ranks since capacity >= m.
# This spreads the subset but does not make the entire space reachable.
# No claim of improved multi-use security; integration awaits analysis.
