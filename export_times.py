#!/usr/bin/env python3
# PAPER ITEMS: bridge between Section 6.1 and 6.2: converts sol_q*.npy from search_times.py into the time
# lists times/times_q*.txt (integers m_j, t_j=m_j/100) that all certificates read.
"""Convert the output of search_times.py (sol_q<q>.npy, columns: time, weight) into the time list
times/times_q<q>.txt used by every certificate: sorted integers m_j with t_j = m_j/100.
Usage:  python3 export_times.py sol_q9.npy [sol_q20.npy ...]
(The weights in the .npy file are double-precision LP output and are discarded; the certificates recompute them.)"""
import sys, os, re
import numpy as np
os.makedirs("times", exist_ok=True)
for f in sys.argv[1:]:
    q = int(re.findall(r"q(\d+)", os.path.basename(f))[0])
    ms = sorted(int(round(t * 100)) for t in np.load(f)[:, 0])
    assert len(set(ms)) == len(ms)
    open("times/times_q%d.txt" % q, "w").write(" ".join(map(str, ms)) + "\n")
    print("q=%d: %d times written to times/times_q%d.txt (t_max = %.2f)" % (q, len(ms), q, max(ms) / 100))
