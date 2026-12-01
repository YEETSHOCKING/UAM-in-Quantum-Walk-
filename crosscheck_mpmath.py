#!/usr/bin/env python3
# PAPER ITEMS: implementation (iii) of Section 6.2 (mpmath.iv) for q=9, and the q=20 cross-check mentioned
# in Section 6.3.
"""Independent cross-check of a certificate with a second interval library (mpmath.iv).
Usage: python3 crosscheck_mpmath.py Q TIMES_FILE      (intended for small q; pure python, slow for q>20)"""
import sys
from mpmath import iv
from uam_certificate import frequency_classes
q=int(sys.argv[1]); ms=[int(x) for x in open(sys.argv[2]).read().split()]
iv.dps=80; N=q-1
cls=frequency_classes(q)
th=[None]+[2*iv.cos(iv.pi*a/q) for a in range(1,N+1)]
reps=sorted(v[1][0] for v in cls.values())
R=len(reps); assert len(ms)==R+1
B=iv.matrix(R+1,R+1); b=iv.matrix(R+1,1)
for j,m in enumerate(ms):
    t=iv.mpf(m)/100
    for i,(a,c) in enumerate(reps): B[i,j]=iv.cos((th[a]-th[c])*t)
    B[R,j]=iv.mpf(1)
for i,(a,c) in enumerate(reps): b[i]=iv.mpf(-1)/N if (c-a)%2==0 else iv.mpf(0)
b[R]=iv.mpf(1)
w=iv.lu_solve(B,b)
ok = all(x.a>0 for x in w)
print("q=%d: all weight enclosures strictly positive:"%q, ok)
print("smallest lower endpoint:", min(x.a for x in w))
if not ok: raise SystemExit('NOT certified')
