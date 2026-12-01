#!/usr/bin/env python3
# PAPER ITEMS: Remark 3.4 (collision criterion agrees with Kang's list for 3<=q<=200; 155 collision-free
# moduli; R=floor(N^2/4)); also the statement in Example 3.2 that q=12 is the smallest modulus with a
# parity collision.
"""Exact parity-collision test for 3 <= q <= QMAX (default 200), and the check R = floor((q-1)^2/4)
for collision-free q.  Compares with Kang's list: collision iff 6|q (q>=12), 15|q or 21|q."""
import sys
from uam_certificate import frequency_classes
QMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 200
mism, free, badR = [], 0, []
for q in range(3, QMAX + 1):
    cls = frequency_classes(q)
    coll = any(len(v[0]) > 1 for v in cls.values())
    pred = (q % 6 == 0 and q >= 12) or q % 15 == 0 or q % 21 == 0
    if coll != pred: mism.append(q)
    if not coll:
        free += 1
        if len(cls) != (q - 1) ** 2 // 4: badR.append(q)
print("q in [3,%d]: disagreements with Kang's collision list: %s" % (QMAX, mism))
print("collision-free moduli: %d ; with R != floor(N^2/4): %s" % (free, badR))
if mism or badR: raise SystemExit('MISMATCH with Kang list or with R=floor(N^2/4)')
