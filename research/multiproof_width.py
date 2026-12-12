import hashlib

HASHES = {32: hashlib.sha256, 48: hashlib.sha384, 64: hashlib.sha512}

def verify(root, height, leaves, proof):
    if type(root) is not bytes or len(root) not in HASHES or type(height) is not int or not 1 <= height <= 20:
        return False, 0
    w = len(root)
    if not 1 <= len(leaves) <= 64 or len(proof) > height * len(leaves):
        return False, 0
    if any(type(i) is not int or not 0 <= i < 1 << height or type(v) is not bytes or len(v) != w for i,v in leaves):
        return False, 0
    if any(leaves[i][0] >= leaves[i+1][0] for i in range(len(leaves)-1)) or any(type(v) is not bytes or len(v) != w for v in proof):
        return False, 0
    s = list(leaves); pos = calls = 0
    for _ in range(height):
        t = []; k = 0
        while k < len(s):
            i,a = s[k]; k += 1
            if not i & 1 and k < len(s) and s[k][0] == i+1:
                b = s[k][1]; k += 1
            else:
                if pos == len(proof): return False, calls
                b = proof[pos]; pos += 1
            t.append((i//2,HASHES[w](b'\x01'+(b+a if i&1 else a+b)).digest())); calls += 1
        s = t
    return pos == len(proof) and s[0][1] == root, calls
