"""Reference Boolean circuit evaluator; not a cryptographic proof."""
from itertools import product


def evaluate(inputs, gates):
    wires = list(inputs)
    if any(v not in (0, 1) for v in wires):
        raise ValueError('Invalid input bit')
    for op, a, b in gates:
        if not (0 <= a < len(wires) and 0 <= b < len(wires)):
            raise ValueError('Invalid wire index')
        if op == 'AND':
            wires.append(wires[a] & wires[b])
        elif op == 'XOR':
            wires.append(wires[a] ^ wires[b])
        else:
            raise ValueError('Invalid gate')
    return tuple(wires)


def evaluate_shared(inputs, gates, masks):
    from mpc import and_shares
    wires = list(inputs)
    masks = iter(masks)
    for op, a, b in gates:
        if not (0 <= a < len(wires) and 0 <= b < len(wires)):
            raise ValueError('Invalid wire index')
        if op == 'AND':
            wires.append(and_shares(wires[a], wires[b], next(masks)))
        elif op == 'XOR':
            wires.append(tuple(x ^ y for x, y in zip(wires[a], wires[b])))
        else:
            raise ValueError('Invalid gate')
    return tuple(wires)


def test():
    from mpc import parity
    gates = [('AND', 0, 1), ('XOR', 1, 2), ('AND', 3, 4)]
    count = 0
    for bits in product(range(2), repeat=15):
        inputs = [bits[i:i+3] for i in range(0, 9, 3)]
        masks = [bits[9:12], bits[12:15]]
        shared = evaluate_shared(inputs, gates, masks)
        assert tuple(map(parity, shared)) == evaluate(tuple(map(parity, inputs)), gates)
        count += 1
    print(count, 'circuit cases passed')


if __name__ == '__main__':
    test()
