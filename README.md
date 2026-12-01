# Uniform Average Mixing on Paths — Preprint and Certificates

**Author:** Shourya Viren, University of Manchester (shourya.viren@student.manchester.ac.uk)

---

## Quick Verification

To check all results, run a single script:

```bash
pip install python-flint mpmath
sh verify_all.sh
```

* **Requirements:** Python 3 (`>= 3.9`), `python-flint`, and `mpmath`.
* **Runtime:** Roughly 10–20 minutes in total (most of the time is spent on step 7).
* **Output:** Ends with `ALL CHECKS PASSED`; any failure stops immediately with an error message.
* **Logs & Checksums:** `verify_log.txt` records the output of one complete run (beginning with software versions). `SHA256SUMS.txt` lists checksums of all source files, which `verify_all.sh` verifies first.

See [CODE_GUIDE.md](CODE_GUIDE.md) for a mapping of which script produces each figure, table, and statement in the paper.

---

## Repository Contents

### Verification & Certificates
| File | Description |
| :--- | :--- |
| `verify_all.sh` | Runs all verification checks below. |
| `uam_certificate.py` | Rigorous Arb certificate for any $q$; `--direct` adds a matrix-exponential check. |
| `p8_stdlib_certificate.py` | $P_8$ certificate using only the Python standard library (outputs `p8_stdlib_output.txt`). |
| `crosscheck_mpmath.py` | Independent crosscheck using a second interval library (`mpmath.iv`) for small $q$. |
| `collisions_check.py` | Exact parity-collision test for $3 \le q \le 200$ (matches Kang's list). |
| `exact_checks.py` | Exact algebraic checks (Example 3.2, $q=9$ relation, independence for $q \le 120$). |
| `p8_report.py` | Generates data for Table 3 and Appendix A of the paper (writes `p8_report.json`). |
| `print_environment.py` | Prints the Python and library versions used. |

### Data & Figures
| File / Directory | Description |
| :--- | :--- |
| `times/times_q*.txt` | Certified time lists: integers $m_j$ where $t_j = m_j / 100$. |
| `results.json` | Certification output used to generate the paper's tables. |
| `figs/*.pdf` | The four figures from the paper. |

### Optional / Regeneration Scripts
*(Not needed for verification)*

| File | Description |
| :--- | :--- |
| `search_times.py`, `export_times.py` | Heuristic search that produced the times and conversion to `times/*.txt` (requires `numpy`, `scipy`). |
| `collect.py`, `gen_tex.py`, `make_figures.py` | Regenerates `results.json`, the paper's tables, and figures (requires `sympy`, `matplotlib`). |
