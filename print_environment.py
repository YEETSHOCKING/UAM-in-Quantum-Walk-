#!/usr/bin/env python3
# PAPER ITEMS: the software versions of Table 5; also printed at the top of verify_log.txt.
"""Print the software versions used for verification."""
import sys, platform
import flint, mpmath
print("Python", sys.version.split()[0], "|", platform.platform())
print("python-flint", flint.__version__, "| FLINT", flint.__FLINT_VERSION__, "(includes Arb)")
print("mpmath", mpmath.__version__)
for name in ("numpy", "scipy", "sympy", "matplotlib"):
    try: print(name, __import__(name).__version__)
    except Exception: print(name, "not installed (needed only for search_times.py / gen_tex.py / make_figures.py)")
