from itertools import product

for a, b, c in product(range(2), repeat=3):
    direct = (not (a and b) or not (a or c), (a and b) or (not b and c), (a and b) or not c)
    bits = (~(a & b) & 1, (a & b) | ((1 ^ b) & c), (a & b) | (1 ^ c))
    assert direct == bits
    print(a, b, c, *bits)
