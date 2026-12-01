#!/usr/bin/env python3
# PAPER ITEMS: writes results.json (certificate for every times_q*.txt, plus direct-check deviations for
# q<=28; usage: python3 collect.py 28). results.json is the source of Table 4, Figure 1, Figure 4, Table 7
# (Appendix B) and of the lists of moduli in the abstract and Theorem 1.2.
"""Re-certify every times_q*.txt and write results.json (used to generate the paper's tables)."""
import glob, re, json, sys
from flint import arb, ctx
import uam_certificate as u
DIRECT_MAX_Q = int(sys.argv[1]) if len(sys.argv) > 1 else 28
out = []
old = {r['q']: r for r in json.load(open('results.json'))} if __import__('os').path.exists('results.json') else {}
for f in sorted(glob.glob('times/times_q*.txt'), key=lambda s: int(re.findall(r'q(\d+)', s)[0])):
    q = int(re.findall(r'q(\d+)', f)[0])
    ms = [int(x) for x in open(f).read().split()]
    ctx.prec = 1024
    B, b, R, K = u.build_system(q, ms)
    w = B.solve(b)
    ws = [w[j, 0] for j in range(K)]
    ok = all(x > 0 for x in ws)
    wmin = min(ws, key=lambda x: x.mid())
    rec = dict(q=q, N=q - 1, R=R, K=K, tmax=max(ms) / 100, ok=bool(ok),
               wmin=wmin.mid().str(6, radius=False), wmin_rad=wmin.rad().str(2, radius=False),
               maxrad=max(x.rad() for x in ws).str(2, radius=False),
               wsum_contains_1=bool((sum(ws, arb(0)) - 1).contains(0)))
    if q == 9:
        rec['weights'] = [x.mid().str(12, radius=False) for x in ws]
        rec['ms'] = sorted(ms)
        # weights listed in the order of sorted times
        order = sorted(range(K), key=lambda j: ms[j])
        rec['weights'] = [ws[j].mid().str(12, radius=False) for j in order]
    if q in old and old[q].get('direct_dev'):
        rec['direct_dev'] = old[q]['direct_dev']
    elif q <= DIRECT_MAX_Q:
        ctx.prec = 2000
        rec['direct_dev'] = "%.2e" % u.direct_check(q, ms, ws)
    print(rec['q'], rec['ok'], rec['wmin'], rec.get('direct_dev'), flush=True)
    out.append(rec)
json.dump(out, open('results.json', 'w'), indent=1)
