#!/usr/bin/env python3
# PAPER ITEMS: the rigorous Arb certificate behind Theorems 1.1 and 1.2 (implementation (ii) of Section
# 6.2); the direct matrix-exponential check (--direct) quoted in Section 6.2 and Table 3. Also the shared
# library (cyc_table, frequency_classes, build_system) imported by crosscheck_mpmath.py,
# collisions_check.py, exact_checks.py, p8_report.py, collect.py and search_times.py.
"""
Rigorous certificate of uniform average mixing (UAM) on the path P_{q-1}.

Requires:  pip install python-flint      (Arb ball arithmetic; nothing else)

For a modulus q (N = q-1 vertices) and a list of rational times t_j = m_j/100:
  1. group the pairs a<b of eigenvalues theta_a = 2cos(a*pi/q) by their *exact* Bohr
     frequency theta_a - theta_b (exact arithmetic in Z[x]/Phi_{2q}(x));
     a class containing both parities of b-a is a "parity collision" (no UAM possible);
  2. build B (R+1 x K) with B[i,j] = cos(Delta_i t_j) and B[R,j] = 1, and
     b_i = -1/N (b-a even), 0 (b-a odd), b_R = 1;
  3. solve B w = b in Arb ball arithmetic (fails if B is singular) and test that every
     component of w is strictly positive (an Arb comparison, hence rigorous);
  4. (--direct) independently recompute  sum_j w_j |exp(i t_j A)|^2  with a rigorous
     matrix exponential and report the maximal deviation from 1/N.
Usage:  python3 uam_certificate.py Q TIMES_FILE [--prec BITS] [--direct]
"""
import sys
from flint import arb, acb, arb_mat, acb_mat, fmpz_poly, ctx

def cyc_table(q):
    """coordinates of x^k (0<=k<2q) in the basis 1,x,..,x^{d-1} of Z[x]/Phi_{2q}(x)"""
    P = fmpz_poly.cyclotomic(2 * q)
    d = P.degree()
    tab = []
    for k in range(2 * q):
        r = fmpz_poly([0] * k + [1]) % P
        tab.append([int(r[i]) for i in range(d)])
    return tab

def frequency_classes(q):
    """dict: exact key of theta_a - theta_b  ->  [set of parities of b-a, list of pairs (a,b)]"""
    N, tab = q - 1, cyc_table(q)
    d = len(tab[0])
    th = [None] + [[tab[a][i] + tab[2 * q - a][i] for i in range(d)] for a in range(1, N + 1)]
    cls = {}
    for a in range(1, N + 1):
        for b in range(a + 1, N + 1):
            key = tuple(th[a][i] - th[b][i] for i in range(d))
            e = cls.setdefault(key, [set(), []])
            e[0].add((b - a) % 2)
            e[1].append((a, b))
    return cls

def build_system(q, ms, den=100):
    N = q - 1
    cls = frequency_classes(q)
    if any(len(v[0]) > 1 for v in cls.values()):
        raise SystemExit("parity collision: P_%d admits no uniform average mixing" % N)
    th = [None] + [2 * (arb(a) / q * arb.pi()).cos() for a in range(1, N + 1)]
    reps = sorted((v[1][0] for v in cls.values()), key=lambda p: float((th[p[0]] - th[p[1]]).mid()))
    R, K = len(reps), len(ms)
    if K != R + 1:
        raise SystemExit("need exactly R+1 = %d times, got %d" % (R + 1, K))
    B, b = arb_mat(R + 1, K), arb_mat(R + 1, 1)
    for j, m in enumerate(ms):
        t = arb(m) / den
        for i, (a, c) in enumerate(reps):
            B[i, j] = ((th[a] - th[c]) * t).cos()
        B[R, j] = arb(1)
    for i, (a, c) in enumerate(reps):
        b[i, 0] = -arb(1) / N if (c - a) % 2 == 0 else arb(0)
    b[R, 0] = arb(1)
    return B, b, R, K

def direct_check(q, ms, w, den=100):
    """max_{k,l} | sum_j w_j |exp(i t_j A)_{kl}|^2 - 1/N |  via a rigorous matrix exponential"""
    N = q - 1
    acc = [[arb(0)] * N for _ in range(N)]
    for j, m in enumerate(ms):
        t = arb(m) / den
        A = acb_mat(N, N)
        for k in range(N - 1):
            A[k, k + 1] = acb(0, t)
            A[k + 1, k] = acb(0, t)
        U = A.exp()
        for k in range(N):
            for l in range(N):
                z = U[k, l]
                acc[k][l] += w[j] * (z.real * z.real + z.imag * z.imag)
    dev = max(float((abs(acc[k][l] - arb(1) / N)).abs_upper()) for k in range(N) for l in range(N))
    return dev

def main():
    q = int(sys.argv[1])
    ms = [int(x) for x in open(sys.argv[2]).read().split()]
    prec = int(sys.argv[sys.argv.index("--prec") + 1]) if "--prec" in sys.argv else 1024
    ctx.prec = prec
    B, b, R, K = build_system(q, ms)
    w = B.solve(b)                          # raises ZeroDivisionError if B is not certified nonsingular
    ws = [w[j, 0] for j in range(K)]
    positive = all(x > 0 for x in ws)
    wmin = min(ws, key=lambda x: x.mid())
    print("q=%d  N=%d  frequency classes R=%d  atoms K=%d  t_max=%s" % (q, q - 1, R, K, max(ms) / 100))
    print("B nonsingular (certified): True")
    print("all weights strictly positive (certified):", positive)
    print("smallest weight enclosure:", wmin.str(12))
    print("largest enclosure radius: ", max(x.rad() for x in ws).str(3, radius=False))
    print("sum of weights:", sum(ws, arb(0)).str(12))
    if "--direct" in sys.argv:
        ctx.prec = max(prec, 2000)
        w2 = [x for x in ws]
        print("direct check  max|avg M(t) - J/N| <= %.3e" % direct_check(q, ms, w2))
    if not positive:
        raise SystemExit("NOT certified")

if __name__ == "__main__":
    main()
