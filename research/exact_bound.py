"""Exact constant-sum capacity for chain caps at least the budget."""
from math import comb

def minimum_chains(bits, budget):
    if bits < 1 or budget < 1:
        raise ValueError('Invalid parameters')
    n = 2
    while comb(budget+n-1,n-1) < 2**bits:
        n += 1
    return n

if __name__ == '__main__':
    for bits in (256,384,512):
        for budget in (128,256,512,1024):
            n = minimum_chains(bits,budget)
            print(bits,budget,n,n*(bits//8))
