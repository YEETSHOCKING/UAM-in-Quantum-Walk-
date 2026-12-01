#!/usr/bin/env python3
# PAPER ITEMS: Example 3.2 (q=12 identity); Section 5 and Proposition 1.4 (q=9: theta_1=theta_2+theta_4,
# rank 3, relation generates all relations); Section 5 (independence of the positive eigenvalues for the
# 50 moduli q<=120 in family (K1)).
"""Exact (integer-arithmetic) checks of the algebraic statements made in the paper.
Needs only python-flint.  Run:  python3 exact_checks.py
  1. Example 3.2:   q=12,  theta_1 - theta_3 = theta_5 - theta_6, one pair with s-r even and one odd.
  2. Section 5 / Proposition 1.4:  q=9, theta_1 = theta_2 + theta_4; theta_1..theta_4 span a Q-space of
     dimension 3, and this relation (a primitive vector) generates all relations among them.
  3. Section 5:  for every q <= 120 in Kang's family (K1) the positive eigenvalues
     theta_1..theta_m, m=floor((q-1)/2), are linearly independent over Q (rank = m)."""
from flint import fmpz_mat
from math import gcd
from uam_certificate import cyc_table

def vectors(q):
    tab = cyc_table(q); d = len(tab[0])
    return lambda a: [tab[a][i] + tab[2 * q - a][i] for i in range(d)]      # theta_a in Z[x]/Phi_{2q}

def rank(rows):
    return fmpz_mat([list(map(int, r)) for r in rows]).rank()

def is_prime(n):
    return n > 1 and all(n % p for p in range(2, int(n ** 0.5) + 1))

# 1. the parity collision at q = 12
th = vectors(12)
diff = lambda a, b: [x - y for x, y in zip(th(a), th(b))]
assert diff(1, 3) == diff(5, 6), "Example 3.2 fails"
assert not any(th(6)), "theta_6 should be 0 for q=12"
assert (3 - 1) % 2 == 0 and (6 - 5) % 2 == 1
print("q=12: theta_1-theta_3 = theta_5-theta_6 exactly; parities of s-r are even and odd  [Example 3.2]")

# 2. q = 9
th = vectors(9)
rel = [x - y - z for x, y, z in zip(th(1), th(2), th(4))]
assert not any(rel), "theta_1 = theta_2 + theta_4 fails"
r = rank([th(a) for a in range(1, 5)])
assert r == 3
rel_vec = (1, -1, 0, -1)                       # coefficients of theta_1..theta_4 in the relation
assert gcd(*[abs(c) for c in rel_vec]) == 1    # primitive; nullity 4-3 = 1, so it generates all relations
print("q=9: theta_1 = theta_2 + theta_4 exactly; rank of theta_1..theta_4 is %d, relation vector %s primitive  [Section 5]" % (r, rel_vec))

# 3. independence for q <= 120 in (K1)
checked = 0
for q in range(3, 121):
    if (q & (q - 1)) == 0 or is_prime(q) or (q % 2 == 0 and is_prime(q // 2)):
        th = vectors(q); m = (q - 1) // 2
        assert rank([th(a) for a in range(1, m + 1)]) == m, "dependent positive eigenvalues at q=%d" % q
        checked += 1
print("%d moduli q<=120 in family (K1): positive eigenvalues linearly independent over Q  [Section 5]" % checked)
print("EXACT CHECKS PASSED")
