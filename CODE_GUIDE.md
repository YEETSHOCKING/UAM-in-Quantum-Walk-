# Code Guide

**Research:** *Uniform Average Mixing on Paths: Computer-Assisted Certificates and Classification up to 63 Vertices*  
**Author:** Shourya Viren

This repository contains the computational implementation, exact rational sampling-time lists, interval-verification programs, finite algebraic checks, certificate metadata, and supporting tools developed for this research.

The repository is organised around two principal activities:

- **Verification:** Independently checking the mathematical results using exact algebra and rigorous interval arithmetic.
- **Computation:** Generating certificate metadata, research figures, and candidate sampling-time supports.

The heuristic search is used only to discover candidate sampling times and is not part of any proof. Every existence result is established independently using exact rational input data and interval-certified linear systems.

---

## 1. Verification

To run the complete verification suite, execute:

```bash
sh verify_all.sh
```

### Requirements

- Python 3.9 or later
- `python-flint==0.9.0` (FLINT 3.6.0, including Arb)
- `mpmath==1.3.0`

Install the Python dependencies using:

```bash
python3 -m pip install python-flint==0.9.0 mpmath==1.3.0
```

A successful complete run ends with:

```text
ALL CHECKS PASSED
```

### What the Verification Suite Checks

The verification programs perform the following checks:

1. **Exact frequency classification:** Cyclotomic frequency grouping and parity-collision comparisons for every modulus from $3$ through $200$.
2. **Exact algebraic identities:** The $q = 12$ collision, the $q = 9$ eigenvalue relation, and the finite independence computation reported through $q = 120$.
3. **Independent $P_8$ verification:** The fixed-point interval certificate using Python integer arithmetic, the `mpmath.iv` cross-checks for $q = 9$ and $q = 20$, and the comparison of the three $P_8$ interval enclosures.
4. **Arb certificates:** Interval certificates for all seventeen supplied sampling-time lists, together with supplementary direct matrix-exponential checks for $q = 9, 20, 25, 27,$ and $28$.
5. **Data consistency:** Consistency of the exact sampling-time lists and stored certificate metadata.

> **Note:** The direct matrix-exponential calculations are supplementary checks. The proofs of the existence results rely on the spectral moment reduction and the interval-certified linear systems.

---

## 2. Verification Matrix

| Mathematical Result | Program(s) | Verification Method |
|---|---|---|
| **Theorem 1.1:** Uniform average mixing on $P_8$ | `uam_certificate.py`, `p8_stdlib_certificate.py`, `crosscheck_mpmath.py` | Nonsingularity of the $17 \times 17$ matrix and strict positivity of its solution, checked using Arb, integer fixed-point intervals, and `mpmath.iv`. |
| **Theorem 1.2:** Further certified paths | `uam_certificate.py`, `collect.py` | Exact frequency classes, interval-enclosed system entries, nonsingularity, and positive weights for each supplied time list. |
| **Example 3.2 & $q = 9$ eigenvalue relation** | `exact_checks.py` | Exact algebraic identities and integer-matrix rank calculations. |
| **Remark 3.4:** Parity collisions for $q \le 200$ | `collisions_check.py` | Exact algebraic equality of Bohr frequencies and comparison with Kang's obstruction list. |
| **$P_8$ certificate & weight enclosures** | `p8_stdlib_certificate.py`, `p8_report.py` | Exact rational times, interval enclosures, reported weights, and agreement across implementations. |
| **Certificate metadata for further paths** | `collect.py` | Recomputed interval metadata for the supplied time lists. |
| **Figures 1–4** | `make_figures.py` | Regeneration from `results.json` and `p8_report.json`. |

---

## 3. Computational Search Method

- `search_times.py` uses a finite uniform time grid and a double-precision phase-I linear programme with column generation to locate candidate supports (parameterised by grid spacing, upper time cutoff, and initial random sample).
- `export_times.py` converts the selected grid points into integer numerators representing exact rational sampling times.
- **Role in proofs:** The search procedure is not a proof of existence; a numerical residual below the search tolerance only identifies an approximate candidate. The subsequent interval-certification procedure reconstructs the linear system from the exact rational sampling times and independently verifies nonsingularity and strict positivity of the solution.
- **Limitations:** The search may fail if the selected grid or time cutoff is inadequate. Such a failure does not establish non-existence.
- **Precomputed data:** The supplied `times/` directory already contains the exact rational time lists used in this research. Re-running the search is not necessary to verify the existing results.

---

## 4. Repository Structure

| File or Directory | Purpose |
|---|---|
| `uam_certificate.py` | Exact frequency grouping, Arb matrix construction, interval certification, and supplementary direct checks. |
| `p8_stdlib_certificate.py` | Independent $P_8$ certificate using Python integer fixed-point interval arithmetic and outward rounding. |
| `crosscheck_mpmath.py` | Independent interval linear-system checks using `mpmath.iv`. |
