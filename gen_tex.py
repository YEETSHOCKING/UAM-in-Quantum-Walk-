#!/usr/bin/env python3
# PAPER ITEMS: builds p8_uam_preprint.tex from paper_template.tex. Generates Tables 2, 4, 6 and 7 and
# fills the numerical entries of Table 3 and the text. Tables 1 and 5 are typed directly in
# paper_template.tex. Reads results.json and p8_report.json.
"""Fill paper_template.tex from results.json and p8_report.json; every table entry comes from a certificate."""
import json, math
from decimal import Decimal, getcontext, ROUND_CEILING, ROUND_FLOOR
from sympy import isprime
getcontext().prec = 60
res = json.load(open('results.json')); rep = json.load(open('p8_report.json'))
cert = sorted(r['q'] for r in res if r['ok'])
def K1(q): return (q & (q - 1)) == 0 or isprime(q) or (q % 2 == 0 and isprime(q // 2))
def K2(q): return (q % 6 == 0 and q >= 12) or q % 15 == 0 or q % 21 == 0
undecided = [q for q in range(3, 400) if not K1(q) and not K2(q) and q not in cert]
qmax = undecided[0] - 1; nmax = qmax - 1
rng = list(range(3, qmax + 1))
assert all((K1(q) or K2(q) or q in cert) for q in rng), "undecided modulus in range"

def sig(x, d, mode):
    x = Decimal(str(x)); e = x.adjusted() - d + 1
    return x.quantize(Decimal(1).scaleb(e), rounding=mode)
def sci(x, d=2, up=True):
    v = sig(x, d, ROUND_CEILING if up else ROUND_FLOOR)
    m, e = ("%.*e" % (d - 1, float(v))).split("e")
    return r"%s\times10^{%d}" % (m, int(e))
def trunc_dec(s, nd):
    return str(Decimal(s).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_FLOOR))

# ---------- Table: the 16 classes of q = 9
rows = []
for i, c in enumerate(rep['classes'], 1):
    (r, s), (mr, ms_) = c['rep'], c['mirror']
    mir = r"own mirror" if r + s == 9 else r"$(%d,%d)$" % (mr, ms_)
    par = "even" if c['parity'] == 0 else "odd"
    ci = r"$-1/8$" if c['parity'] == 0 else r"$0$"
    rows.append(r"%d & $(%d,%d)$ & %s & $%.6f$ & %s & %s \\" % (i, r, s, mir, c['delta'], par, ci))
p8class = r"""\begin{table}[ht]
\centering
\caption{The $16$ frequency classes for $q=9$, ordered by decreasing frequency. Each class has a representative $(r,s)$ with $r+s\le9$ and a mirror pair $(9-s,9-r)$; the four classes with $r+s=9$ are their own mirrors. $c_i$ is the coherence prescribed by~\eqref{eq:target}.}\label{tab:classes9}
\small
\begin{tabular}{@{}cccccc@{}}
\toprule
$i$ & representative $(r,s)$ & mirror $(9-s,9-r)$ & $\Delta_{rs}=\theta_r-\theta_s$ & $s-r$ & $c_i$\\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\end{table}"""

# ---------- Appendix A table
trs = []
for j, (m, w) in enumerate(zip(rep['ms'], rep['w30']), 1):
    trs.append(r"%d & %d & $%s$ \\" % (j, m, w))
p8cert = r"""\begin{table}[ht]
\centering
\caption{The certificate of Theorem~\ref{thm:P8}: times $t_j=m_j/100$ (exact) and weights $w_j$ to $30$ decimals.}\label{tab:certP8}
\small
\begin{tabular}{@{}rrl@{}}
\toprule
$j$ & $m_j$ & $w_j$\\
\midrule
""" + "\n".join(trs) + r"""
\bottomrule
\end{tabular}
\end{table}"""

# ---------- Results table
lines = []
for r in res:
    lo = sig(Decimal(r['wmin']) * (1 - Decimal('1e-5')) - Decimal(r['wmin_rad']), 3, ROUND_FLOOR)
    lines.append(r"%d & %d & %d & %d & %.1f & $%s$ & $%s$ \\" % (r['q'], r['N'], r['R'], r['K'], r['tmax'], sci(lo, 3, up=False), sci(r['maxrad'], 2)))
restab = r"""\begin{table}[ht]
\centering
\caption{Certified cases. $R$ is the number of distinct Bohr frequencies and $K=R+1$ the number of times; $t_{\max}$ is the largest time. The last two columns give a certified lower bound for the smallest weight and the largest radius of a weight enclosure (Arb, $1024$ bits). In every row $B$ is certified nonsingular and all weights are certified positive. Row $q=9$ is the case of Theorem~\ref{thm:P8}.}\label{tab:results}
\small
\begin{tabular}{@{}rrrrrll@{}}
\toprule
$q$ & $n=q-1$ & $R$ & $K$ & $t_{\max}$ & smallest weight $\ge$ & max.\ radius\\
\midrule
""" + "\n".join(lines) + r"""
\bottomrule
\end{tabular}
\end{table}"""

# ---------- Status table
def basis(q):
    if K1(q):
        if isprime(q): return "K1, prime"
        if q % 2 == 0 and isprime(q // 2): return r"K1, $2\cdot$prime"
        return r"K1, $2^k$"
    if q in cert: return "Thm"
    d = []
    if q % 6 == 0 and q >= 12: d.append("6")
    if q % 15 == 0: d.append("15")
    if q % 21 == 0: d.append("21")
    return "K2, " + ",".join(d)
per = 16; blocks = [rng[i:i + per] for i in range(0, len(rng), per)]
rowsS = []
for k in range(per):
    cells = []
    for b in blocks:
        cells.append(("%d & %s" % (b[k], basis(b[k]))) if k < len(b) else " & ")
    rowsS.append(" & ".join(cells) + r" \\")
spec = "@{}" + "|".join(["rl"] * len(blocks)).replace("|", "@{\\quad}") + "@{}"
statustab = r"""\begin{table}[ht]
\centering
\caption{Basis of the status of each $q$, $3\le q\le @@QMAX@@$.}\label{tab:status}
\footnotesize
\begin{tabular}{%s}
\toprule
%s
\bottomrule
\end{tabular}
\end{table}""" % (spec, "\n".join(rowsS))

direct = {r['q']: float(r['direct_dev']) for r in res if r.get('direct_dev')}
tmaxall = max(r['tmax'] for r in res)
sub = {
 '@@QMAX@@': str(qmax), '@@NMAX@@': str(nmax),
 '@@CERTLIST@@': ",\\allowbreak\\ ".join(str(q) for q in cert if q != 9),
 '@@P8CLASSTABLE@@': p8class, '@@P8CERTTABLE@@': p8cert, '@@RESULTTABLE@@': restab, '@@STATUSTABLE@@': statustab,
 '@@MINGAP@@': "$%.2f$" % (math.floor(rep['min_gap_between_frequencies'] * 100) / 100),
 '@@WMINLOWER@@': "$" + trunc_dec(rep['wmin_lower30'], 20) + "$",
 '@@STDWIDTH@@': "$" + sci(rep['std_max_width']) + "$", '@@MPMWIDTH@@': "$" + sci(rep['mpmath_max_width']) + "$",
 '@@ARBRAD@@': "$" + sci(rep['arb_max_radius']) + "$",
 '@@MINPIVOT@@': "$%.2f$" % (math.floor(float(rep['min_abs_pivot_lower']) * 100) / 100),
 '@@AGREE@@': str(rep['agree_digits']),
 '@@DIRECT9@@': "$" + sci(direct[9], 1) + "$",
 '@@DIRECTMAX@@': "$" + sci(max(v for q, v in direct.items()), 1) + "$",
 '@@TMAXALL@@': "%d" % round(tmaxall, -3),
}
s = open('paper_template.tex').read()
for k, v in sub.items(): s = s.replace(k, v)
# the status table caption contains a placeholder itself
s = s.replace('@@QMAX@@', str(qmax))
assert '@@' not in s, [x for x in s.split() if '@@' in x][:5]
open('p8_uam_preprint.tex', 'w').write(s)
print("qmax", qmax, "| certified", cert, "| tmax", tmaxall)
