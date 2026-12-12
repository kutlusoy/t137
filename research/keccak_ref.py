"""Bit-level Keccak-f reference for circuit development."""
import hashlib

RC = (0x1,0x8082,0x800000000000808a,0x8000000080008000,0x808b,0x80000001,0x8000000080008081,0x8000000000008009,0x8a,0x88,0x80008009,0x8000000a,0x8000808b,0x800000000000008b,0x8000000000008089,0x8000000000008003,0x8000000000008002,0x8000000000000080,0x800a,0x800000008000000a,0x8000000080008081,0x8000000000008080,0x80000001,0x8000000080008008)
ROT = ((0,36,3,41,18),(1,44,10,45,2),(62,6,43,15,61),(28,55,25,21,56),(27,20,39,8,14))


def permute(a):
    for rc in RC:
        c = [[a[x][0][z]^a[x][1][z]^a[x][2][z]^a[x][3][z]^a[x][4][z] for z in range(64)] for x in range(5)]
        b = [[[0]*64 for _ in range(5)] for _ in range(5)]
        for x in range(5):
            for y in range(5):
                for z in range(64):
                    b[y][(2*x+3*y)%5][(z+ROT[x][y])%64] = a[x][y][z]^c[(x-1)%5][z]^c[(x+1)%5][(z-1)%64]
        a = [[[b[x][y][z]^((1^b[(x+1)%5][y][z])&b[(x+2)%5][y][z]) for z in range(64)] for y in range(5)] for x in range(5)]
        for z in range(64):
            a[0][0][z] ^= (rc>>z)&1
    return a


def shake256_short(data):
    if len(data)>135:
        raise ValueError('Single absorption block only')
    p = bytearray(200)
    p[:len(data)] = data
    p[len(data)] = 0x1f
    p[135] |= 0x80
    a = [[[(p[8*(x+5*y)+z//8]>>(z%8))&1 for z in range(64)] for y in range(5)] for x in range(5)]
    a = permute(a)
    return bytes(sum(a[(i//8)%5][i//40][8*(i%8)+j]<<j for j in range(8)) for i in range(64))


if __name__ == '__main__':
    for n in range(136):
        data = bytes(range(n))
        assert shake256_short(data) == hashlib.shake_256(data).digest(64), n
    print('136 SHAKE256 reference comparisons passed')
