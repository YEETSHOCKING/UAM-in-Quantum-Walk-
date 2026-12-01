#!/usr/bin/env python3
# PAPER ITEMS: Figure 1 (status of every q<=64), Figure 2 (the 28 pairs for q=9), Figure 3 (the P_8
# certificate), Figure 4 (smallest weight and largest time). Reads results.json and p8_report.json; writes
# figs/*.pdf.
"""Draw the four figures of the paper from results.json and p8_report.json (needs matplotlib)."""
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from sympy import isprime

plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "cm", "font.size": 8.5,
                     "axes.linewidth": 0.6, "pdf.fonttype": 42})
BLUE, ORANGE, GREY = "#9ecae1", "#fdae6b", "#4d4d4d"
res = json.load(open("results.json")); rep = json.load(open("p8_report.json"))
cert = sorted(r["q"] for r in res if r["ok"])
def K1(q): return (q & (q - 1)) == 0 or isprime(q) or (q % 2 == 0 and isprime(q // 2))
def K2(q): return (q % 6 == 0 and q >= 12) or q % 15 == 0 or q % 21 == 0

# ---- Figure 1: status of every modulus 3 <= q <= 64
fig, ax = plt.subplots(figsize=(6.0, 2.15))
per_row = 16; qs = list(range(3, 65))
for i, q in enumerate(qs):
    row, col = divmod(i, per_row)
    if K1(q):   fc, hatch = BLUE, None
    elif q in cert: fc, hatch = ORANGE, None
    elif K2(q): fc, hatch = "white", "////"
    else: raise SystemExit("undecided modulus %d" % q)
    ax.add_patch(Rectangle((col, -row), 0.92, 0.82, facecolor=fc, edgecolor=GREY, lw=0.6, hatch=hatch))
    ax.text(col + 0.46, -row + 0.41, str(q), ha="center", va="center", fontsize=8)
ax.set_xlim(-0.1, per_row); ax.set_ylim(-3.2, 1.0); ax.axis("off")
handles = [Rectangle((0, 0), 1, 1, facecolor=BLUE, edgecolor=GREY), Rectangle((0, 0), 1, 1, facecolor=ORANGE, edgecolor=GREY),
           Rectangle((0, 0), 1, 1, facecolor="white", edgecolor=GREY, hatch="////")]
ax.legend(handles, ["UAM, Kang (K1)", "UAM, this paper (Thms 1.1, 1.2)", "no UAM, Kang (K2)"], loc="lower center",
          ncol=3, frameon=False, bbox_to_anchor=(0.5, -0.12), fontsize=8, handlelength=1.6)
fig.savefig("figs/fig_status.pdf", bbox_inches="tight"); plt.close(fig)

# ---- Figure 2: the 28 pairs of q = 9 and their 16 frequency classes
fig, ax = plt.subplots(figsize=(3.9, 3.7)); q = 9
idx = {}
for i, c in enumerate(rep["classes"], 1):
    idx[tuple(c["rep"])] = (i, c["parity"]); idx[tuple(c["mirror"])] = (i, c["parity"])
for r in range(1, 9):
    for s in range(r + 1, 9):
        i, par = idx[(r, s)]
        fc = "#fdd0a2" if par == 0 else "#deebf7"
        self_mirror = (r + s == q)
        ax.add_patch(Rectangle((r - 0.5, s - 0.5), 1, 1, facecolor=fc, edgecolor=GREY if not self_mirror else "black",
                               lw=0.6 if not self_mirror else 1.8, zorder=3 if self_mirror else 1))
        ax.text(r, s, str(i), ha="center", va="center", fontsize=8.5)
ax.set_xlim(0.5, 8.5); ax.set_ylim(8.5, 0.5)
ax.set_xticks(range(1, 8)); ax.set_yticks(range(2, 9)); ax.set_xlabel("$r$"); ax.set_ylabel("$s$")
ax.set_aspect("equal"); ax.tick_params(length=2)
for sp in ("top", "right"): ax.spines[sp].set_visible(False)
leg = [Rectangle((0, 0), 1, 1, facecolor="#fdd0a2", edgecolor=GREY), Rectangle((0, 0), 1, 1, facecolor="#deebf7", edgecolor=GREY),
       Rectangle((0, 0), 1, 1, facecolor="white", edgecolor="black", lw=1.6)]
ax.legend(leg, ["$s-r$ even: target $-1/8$", "$s-r$ odd: target $0$", "$r+s=9$ (own mirror)"], loc="upper right",
          bbox_to_anchor=(1.0, 1.0), frameon=False, fontsize=7.5)
fig.savefig("figs/fig_classes_q9.pdf", bbox_inches="tight"); plt.close(fig)

# ---- Figure 3: the P_8 certificate
ms = rep["ms"]; w = [float(x) for x in rep["w30"]]
fig, ax = plt.subplots(figsize=(5.2, 2.1))
ax.vlines([m / 100 for m in ms], 0, w, color="#08519c", lw=1.2)
ax.plot([m / 100 for m in ms], w, "o", ms=3.4, color="#08519c")
ax.set_xlabel("time $t_j$"); ax.set_ylabel("weight $w_j$"); ax.set_xlim(0, 100); ax.set_ylim(0, 0.15)
for sp in ("top", "right"): ax.spines[sp].set_visible(False)
fig.savefig("figs/fig_p8_certificate.pdf", bbox_inches="tight"); plt.close(fig)

# ---- Figure 4: smallest weight and largest time over the certified moduli
qs_ = [r["q"] for r in res]; wmin = [float(r["wmin"]) for r in res]; tmax = [r["tmax"] for r in res]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.0, 1.95))
a1.semilogy(qs_, wmin, "o", ms=3.4, color="#08519c"); a1.set_xlabel("$q$"); a1.set_ylabel("smallest weight")
a2.semilogy(qs_, tmax, "s", ms=3.4, color="#a63603"); a2.set_xlabel("$q$"); a2.set_ylabel("largest time")
for a in (a1, a2):
    for sp in ("top", "right"): a.spines[sp].set_visible(False)
fig.tight_layout(); fig.savefig("figs/fig_scales.pdf", bbox_inches="tight"); plt.close(fig)
print("figures written to figs/")
