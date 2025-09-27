import hashlib

# elliptic curve over F_p
p = 9739
a = 497
b = 1768

O = None  # point at infinity

def inv_mod(k, p):
    """modular inverse"""
    return pow(k, -1, p)

def ecc_add(P, Q):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q

    if x1 == x2 and (y1 + y2) % p == 0:
        return None  # point at infinity

    if P != Q:
        lam = (y2 - y1) * inv_mod(x2 - x1, p) % p
    else:
        lam = (3 * x1 * x1 + a) * inv_mod(2 * y1, p) % p

    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p

    return (x3, y3)

def ecc_mul(k, P):
    result = O
    addend = P
    while k > 0:
        if k & 1:
            result = ecc_add(result, addend)
        addend = ecc_add(addend, addend)
        k >>= 1
    return result

G = (1804,5368)
for i in range(10000):
    answer = ecc_mul(i, G)
    if answer is None:
        continue
    if answer[0] == 4726:
        b = ecc_mul(6534, answer)
        hexd = hashlib.sha1(str(answer[0]).encode()).hexdigest()
        print("i =", i, "point =", b, "sha1(x) =", hexd)
