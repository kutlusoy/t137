"""Streaming Merkle root and authentication path."""
def streaming(leaves, height, target, parent):
    if not 0 <= target < 1 << height:
        raise ValueError("target")
    stack = []
    auth = [None] * height
    count = 0
    for i, leaf in enumerate(leaves):
        if i >= 1 << height:
            raise ValueError("too many leaves")
        count += 1
        node, level, index = leaf, 0, i
        while True:
            if level < height and index == ((target >> level) ^ 1):
                auth[level] = node
            if not stack or stack[-1][0] != level:
                stack.append((level, index, node))
                break
            _, left_index, left = stack.pop()
            assert left_index + 1 == index
            index >>= 1
            level += 1
            node = parent(level, index, left, node)
    if count != 1 << height or len(stack) != 1:
        raise ValueError("leaf count")
    return stack[0][2], b''.join(auth)
