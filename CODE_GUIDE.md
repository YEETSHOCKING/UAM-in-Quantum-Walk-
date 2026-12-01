# Code guide

Paper: *Uniform average mixing on paths: the first unresolved cases and a computer-assisted classification* (S. Viren).

Two groups of scripts:

* **Verification scripts** check the mathematical claims. Needs only `python3` and `pip install python-flint mpmath`. One command runs all of them: `sh verify_all.sh`.
* **Production scripts** produce the paper's tables and figures from the certificate data, and the heuristic search that found the times. They need extra packages (listed per script) and are **not** needed to verify anything.

## Which script produces which figure

| Paper item | Script | Reads | Writes |
|---|---|---|---|
| Figure 1: status of every modulus 3 ≤ q ≤ 64 | `make_figures.py` | `results.json` (list of certified q; Kang's rules K1/K2 are coded in the script) | `figs/fig_status.pdf` |
| Figure 2: the 28 pairs for q = 9 and their 16 classes | `make_figures.py` | `p8_report.json` | `figs/fig_classes_q9.pdf` |
| Figure 3: the P₈ certificate (times and weights) | `make_figures.py` | `p8_report.json` | `figs/fig_p8_certificate.pdf` |
| Figure 4: smallest weight and largest time vs q | `make_figures.py` | `results.json` | `figs/fig_scales.pdf` |

## Which script produces which table

| Paper item | Produced by | Data comes from |
|---|---|---|
| Table 1: earlier work and its role | typed directly in `paper_template.tex` | – |
| Table 2: the 16 frequency classes for q = 9 | `gen_tex.py` | `p8_report.json` ← `p8_report.py` |
| Table 3: certified quantities for P₈ | layout in `paper_template.tex`, numbers filled by `gen_tex.py` | pivots, widths, minimum weight: `p8_report.py` (reads the output of `p8_stdlib_certificate.py`); direct-check bound: `results.json` ← `collect.py` ← `uam_certificate.py --direct` |
| Table 4: certified cases, q = 9 … 57 | `gen_tex.py` | `results.json` ← `collect.py` ← `uam_certificate.py` |
| Table 5: software environment | typed in `paper_template.tex` | copied from the output of `print_environment.py` |
| Table 6 (Appendix A): times and weights for P₈ | `gen_tex.py` | `p8_report.json` ← `p8_report.py` |
| Table 7 (Appendix B): status of every q ≤ 64 | `gen_tex.py` | Kang's rules (coded in `gen_tex.py`) and the certified list in `results.json` |

`gen_tex.py` also fills every number quoted inside the text that is machine-generated (lists of moduli, q_max, the bounds 4×10⁻³⁰⁰ and 3×10⁻²⁶⁹, the agreement of 57 decimals, and so on).

## Which script backs which statement in the text

| Statement in the paper | Script |
|---|---|
| Theorem 1.1 and Theorem 1.2 (nonsingularity and positivity of the weights) | `uam_certificate.py` (Arb); for q = 9 also `p8_stdlib_certificate.py` and `crosscheck_mpmath.py` |
| Section 6.2 (i) standard-library interval implementation | `p8_stdlib_certificate.py` |
| Section 6.2 (ii) Arb implementation | `uam_certificate.py` |
| Section 6.2 (iii) mpmath.iv implementation (q = 9; q = 20 in Section 6.3) | `crosscheck_mpmath.py` |
| Section 6.2 direct matrix-exponential check (q ≤ 28) | `uam_certificate.py --direct`, recorded by `collect.py` |
| Agreement of the three implementations to 57 decimals | `p8_report.py` |
| Remark 3.4: collision criterion agrees with Kang's list for q ≤ 200; 155 collision-free moduli; R = ⌊N²/4⌋ | `collisions_check.py` |
| Example 3.2: q = 12 collision; q = 12 is the smallest modulus with a collision | `exact_checks.py`; minimality also follows from `collisions_check.py` |
| Section 5, Proposition 1.4: θ₁ = θ₂ + θ₄, rank 3, relation generates all relations (q = 9) | `exact_checks.py` |
| Section 5: positive eigenvalues independent for the 50 moduli q ≤ 120 in family (K1) | `exact_checks.py` |
| Section 6.1: the times were found by a semi-infinite LP | `search_times.py` → `export_times.py` (not part of the proof) |

## The scripts one by one

| Script | Purpose | Needs | Typical command |
|---|---|---|---|
| `uam_certificate.py` | Rigorous certificate for any q (and shared library: exact frequency classes, linear system, direct check) | python-flint | `python3 uam_certificate.py 9 times/times_q9.txt --direct` |
| `p8_stdlib_certificate.py` | P₈ certificate with Python integers only | standard library | `python3 p8_stdlib_certificate.py > p8_stdlib_output.txt` |
| `crosscheck_mpmath.py` | Second interval library for small q | python-flint, mpmath | `python3 crosscheck_mpmath.py 20 times/times_q20.txt` |
| `collisions_check.py` | Exact collision test, 3 ≤ q ≤ 200 | python-flint | `python3 collisions_check.py 200` |
| `exact_checks.py` | Exact algebraic statements of Sections 3 and 5 | python-flint | `python3 exact_checks.py` |
| `p8_report.py` | P₈ data for Tables 2, 3, 6 and Figures 2, 3 | python-flint, mpmath; run `p8_stdlib_certificate.py` first | `python3 p8_report.py` |
| `collect.py` | Re-certify every `times/times_q*.txt` and write `results.json` | python-flint | `python3 collect.py 28` |
| `make_figures.py` | The four figures | matplotlib, sympy | `python3 make_figures.py` |
| `gen_tex.py` | Assemble `p8_uam_preprint.tex` from the template and the data | sympy | `python3 gen_tex.py` |
| `print_environment.py` | Software versions | python-flint, mpmath | `python3 print_environment.py` |
| `search_times.py` | Heuristic search for the times (Section 6.1) | numpy, scipy, python-flint | `python3 search_times.py 9 100 0.01` |
| `export_times.py` | Turn the search output into `times/times_q*.txt` | numpy | `python3 export_times.py sol_q9.npy` |
| `verify_all.sh` | Runs the verification scripts in order | python-flint, mpmath | `sh verify_all.sh` |

## Full pipeline, in order

1. `search_times.py Q T MESH` → `sol_qQ.npy` (heuristic; q = 9 uses `9 100 0.01`, larger q use windows up to 30000, see Section 6.1)
2. `export_times.py sol_qQ.npy` → `times/times_qQ.txt`
3. `uam_certificate.py Q times/times_qQ.txt` → the certificate (this is the proof step)
4. `p8_stdlib_certificate.py`, `crosscheck_mpmath.py`, `p8_report.py` → the three-way check for P₈ and `p8_report.json`
5. `collect.py 28` → `results.json`
6. `make_figures.py` → `figs/*.pdf`; `gen_tex.py` → `p8_uam_preprint.tex`; then `pdflatex` three times

Steps 1–2 are only needed to find new times; steps 3–4 are what a referee should run. The shipped `times/` files already contain the outputs of steps 1–2.

## Notes

* The paper's time lists are exact rationals t = m/100, so nothing is rounded between the search and the certificate.
* Some exploratory scripts used while investigating a possible proof for all q (single-circle tests, margin computations) are not part of the paper and are not included.
