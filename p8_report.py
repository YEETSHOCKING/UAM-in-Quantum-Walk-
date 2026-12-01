#!/usr/bin/env python3
# PAPER ITEMS: writes p8_report.json, from which gen_tex.py builds Table 2 (the 16 classes), Table 3
# (certified quantities), Table 6 (Appendix A: times and weights); make_figures.py draws Figures 2 and 3
# from it. Needs p8_stdlib_output.txt (run p8_stdlib_certificate.py first).
"""Collect the P_8 certificate data used in the paper: weights to 30 decimals with certified error,
the 16 frequency classes, and the agreement between the three independent implementations.
Needs p8_stdlib_output.txt (run p8_stdlib_certificate.py first), python-flint and mpmath."""
import json, re
from decimal import Decimal, getcontext, ROUND_FLOOR
getcontext().prec = 120
from flint import arb, ctx
from mpmath import iv, mp, mpf
import uam_certificate as u

q = 9
ms = [int(x) for x in open('times/times_q9.txt').read().split()]
# --- (ii) Arb
ctx.prec = 1024
B, b, R, K = u.build_system(q, ms)
w = B.solve(b); ws = [w[j, 0] for j in range(K)]
arb_mid = [Decimal(x.mid().str(70, radius=False)) for x in ws]
arb_rad = max(float(x.rad()) for x in ws)
# --- (i) standard library enclosures (parsed from the program output)
std = {}
for line in open('p8_stdlib_output.txt'):
    m = re.match(r't=(\d+)/100 \[([\d.]+), ([\d.]+)\]', line)
    if m: std[int(m.group(1))] = (Decimal(m.group(2)), Decimal(m.group(3)))
assert sorted(std) == sorted(ms)
std_lo = [std[m][0] for m in ms]; std_hi = [std[m][1] for m in ms]
std_width = max(h - l for l, h in zip(std_lo, std_hi))
# --- (iii) mpmath.iv
iv.dps = 80
cls = u.frequency_classes(q)
th = [None] + [2 * iv.cos(iv.pi * a / q) for a in range(1, q)]
reps = sorted(v[1][0] for v in cls.values())     # same row order as crosscheck_mpmath.py
Rr = len(reps)
Bm = iv.matrix(Rr + 1, Rr + 1); bm = iv.matrix(Rr + 1, 1)
for j, m in enumerate(ms):
    t = iv.mpf(m) / 100
    for i, (a, c) in enumerate(reps): Bm[i, j] = iv.cos((th[a] - th[c]) * t)
    Bm[Rr, j] = iv.mpf(1)
for i, (a, c) in enumerate(reps): bm[i] = iv.mpf(-1) / 8 if (c - a) % 2 == 0 else iv.mpf(0)
bm[Rr] = iv.mpf(1)
wm = iv.lu_solve(Bm, bm)
mp.dps = 80
mpm_mid = [Decimal(str(mpf(x.a) / 2 + mpf(x.b) / 2)) for x in wm]
mpm_lo_ok = all(x.a > 0 for x in wm)
# --- agreement of the three implementations (all 17 weights)
def agree(a, b): 
    d = abs(a - b)
    return 999 if d == 0 else int(-d.log10() // 1)
std_mid = [(l + h) / 2 for l, h in zip(std_lo, std_hi)]
digits = min(min(agree(a, s), agree(a, m_)) for a, s, m_ in zip(arb_mid, std_mid, mpm_mid))
# --- 30-decimal values (each within 1e-30 of the exact weight) and certified lower bound of the smallest weight
Q30 = Decimal(1).scaleb(-30)
w30 = [str(x.quantize(Q30)) for x in arb_mid]
jmin = min(range(K), key=lambda j: arb_mid[j])
wmin_lower = std_lo[jmin].quantize(Q30, rounding=ROUND_FLOOR)
# --- the 16 classes with their representative pairs
rows = []
for key, (par, pairs) in cls.items():
    a, c = [p for p in pairs if p[0] + p[1] <= q][0]
    d = 2 * (arb(a) / q * arb.pi()).cos() - 2 * (arb(c) / q * arb.pi()).cos()
    rows.append(dict(rep=[a, c], mirror=[q - c, q - a], delta=float(d.mid()), parity=(c - a) % 2))
rows.sort(key=lambda r: -r['delta'])
ds = [r['delta'] for r in rows]
mingap = min(abs(x - y) for i, x in enumerate(ds) for y in ds[i + 1:])
import runpy, io, contextlib
_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    _g = runpy.run_path('p8_stdlib_certificate.py')
_S = _g['S']
min_pivot = min(min(abs(p.lo), abs(p.hi)) for p in _g['pivots']) / _S
mpm_width = max(mpf(x.b) - mpf(x.a) for x in wm)
rep = dict(min_abs_pivot_lower="%.4f" % float(min_pivot), n_pivots=len(_g['pivots']), mpmath_max_width="%.2e" % float(mpm_width), ms=ms, w30=w30, arb_max_radius="%.3e" % arb_rad, std_max_width="%.3e" % std_width,
           agree_digits=digits, mpmath_all_positive=bool(mpm_lo_ok), wmin_lower30=str(wmin_lower),
           classes=rows, min_gap_between_frequencies=mingap)
json.dump(rep, open('p8_report.json', 'w'), indent=1)
print("weights listed to 30 decimals; Arb radius %.2e; stdlib max width %.2e; all three agree on >= %d decimals" % (arb_rad, std_width, digits))
print("smallest weight certified >=", wmin_lower, "| min gap between the 16 frequencies: %.4f" % mingap)
