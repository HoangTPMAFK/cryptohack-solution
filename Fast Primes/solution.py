#!/usr/bin/env python3
# factor_by_structure.py
# Usage:
#   python factor_by_structure.py <n>            # n as integer
#   python factor_by_structure.py --key key.pem  # read n from PEM

import sys, math
from Crypto.PublicKey import RSA

# first 40 primes (same as challenge's sieve output)
PRIMES40 = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,
            73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173]

e = 65537

def primorial(primes):
    M = 1
    for p in primes:
        M *= p
    return M

def inv_mod(a, m):
    # pow(a, -1, m) works in py3.8+
    return pow(a, -1, m)

def crt_pair(r1, m1, r2, m2):
    # Solve x ≡ r1 (mod m1), x ≡ r2 (mod m2)
    # Return (r, m) where m = lcm(m1,m2) and r in [0,m-1], or None if inconsistent
    g = math.gcd(m1, m2)
    if (r2 - r1) % g != 0:
        return None
    # Use standard CRT
    m1_g = m1 // g
    m2_g = m2 // g
    # compute inverse of m1_g mod m2_g
    inv = pow(m1_g, -1, m2_g)
    x = ( ( (r2 - r1) // g ) * inv ) % m2_g
    r = (r1 + m1 * x) % (m1 * m2_g)
    return r, m1 * m2_g

def all_powers_set(base, mod):
    # return set of all values base^t mod mod until cycle repeats
    seen = set()
    cur = 1 % mod
    vals = []
    while cur not in seen:
        seen.add(cur)
        vals.append(cur)
        cur = (cur * base) % mod
    return set(vals)

def candidate_residues_for_prime(n_mod_pi, pi):
    # compute set S = {e^a mod pi} then return residues r in S such that exists s in S with r*s ≡ n_mod_pi
    S = all_powers_set(e % pi, pi)
    invs = {x: pow(x, -1, pi) for x in S if x % pi != 0}
    candidates = []
    for r in S:
        if r % pi == 0:
            continue
        needed = (n_mod_pi * invs[r]) % pi
        if needed in S:
            candidates.append(r)
    return candidates

def combine_candidates_backtrack(n, primes=PRIMES40, limit_nodes=10_000_000):
    M = primorial(primes)
    n_mods = [n % p for p in primes]
    # for each small prime produce list of possible residues for p mod pi
    options = []
    for pi, nmod in zip(primes, n_mods):
        cand = candidate_residues_for_prime(nmod, pi)
        if not cand:
            # If empty -> no solution
            print(f"No residue candidates for prime {pi}, abort.")
            return None
        options.append((pi, cand))
    # sort by fewest options to reduce branching
    options.sort(key=lambda x: len(x[1]))
    # backtracking combine via incremental CRT
    solutions = []

    # iterative DFS stack: (idx, r_cur, m_cur)
    stack = [(0, 0, 1)]
    nodes = 0
    while stack:
        idx, rcur, mcur = stack.pop()
        nodes += 1
        if nodes % 1000000 == 0:
            print(f"visited {nodes} nodes, stack size {len(stack)}")
        if nodes > limit_nodes:
            print("node limit reached, aborting")
            break
        if idx == len(options):
            # full modulus built: rcur mod mcur (should equal modulo M at end)
            solutions.append((rcur % mcur, mcur))
            continue
        pi, cand = options[idx]
        for rpi in cand:
            # combine rcur (mod mcur) with rpi (mod pi)
            if mcur == 1:
                rnew, mnew = rpi % pi, pi
            else:
                crt_res = crt_pair(rcur, mcur, rpi % pi, pi)
                if crt_res is None:
                    continue
                rnew, mnew = crt_res
            stack.append((idx+1, rnew, mnew))
    # filter only those with modulus == M
    full = [r for (r,m) in solutions if m == M]
    return full, M

def find_pq_from_n(n, max_nodes=5_000_000):
    print("computing candidates by CRT over small primes...")
    candidates, M = combine_candidates_backtrack(n, PRIMES40, limit_nodes=max_nodes)
    if not candidates:
        print("No full CRT candidates found (or aborted).")
        return None
    print(f"{len(candidates)} residue candidates modulo M found.")
    sqrt_n = math.isqrt(n)
    # allowed k range from challenge: 2**28 .. 2**29-1
    kmin = 2**28
    kmax = 2**29 - 1
    for r in candidates:
        # estimate k around sqrt(n)
        k0 = (sqrt_n - r) // M
        for kk in range(max(kmin, k0-2), min(kmax, k0+2) + 1):
            p_cand = r + kk * M
            if p_cand <= 1:
                continue
            if n % p_cand == 0:
                q = n // p_cand
                return int(p_cand), int(q)
    return None

def read_n_from_pem(path):
    data = open(path, 'rb').read()
    key = RSA.import_key(data)
    return key.n

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:\n  python factor_by_structure.py <n>\n  python factor_by_structure.py --key key.pem")
        sys.exit(1)
    if sys.argv[1] == "--key":
        n = read_n_from_pem(sys.argv[2])
    else:
        n = int(sys.argv[1])

    print("n bitlength:", n.bit_length())
    res = find_pq_from_n(n, max_nodes=8_000_000)
    if res:
        p, q = res
        print("FOUND p, q:")
        print("p =", p)
        print("q =", q)
    else:
        print("No factor found (increase max_nodes or adjust strategy).")
