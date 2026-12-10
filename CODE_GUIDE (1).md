# Code Guide

**Research:** *Uniform Average Mixing on Paths: Computer-Assisted Certificates and Classification up to 63 Vertices*  
**Author:** S. Viren

This repository contains the computational implementation, exact rational sampling-time lists, interval-verification programs, finite algebraic checks, certificate metadata, and supporting tools developed for this research.

The repository is organised around two principal activities:

- **Verification:** Independently checking the mathematical results using exact algebra and rigorous interval arithmetic.
- **Computation:** Generating certificate metadata, research figures, and candidate sampling-time supports.

The heuristic search is used only to discover candidate sampling times. It is not part of any proof. Every existence result is established independently using exact rational input data and interval-certified linear systems.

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

### What the verification suite checks

The verification programs perform the following checks:

1. **Exact frequency classification:** Cyclotomic frequency grouping and parity-collision comparisons for every modulus from 3 through 200.

2. **Exact algebraic identities:** The q = 12 collision, the q = 9 eigenvalue relation, and the finite independence computation reported through q = 120.

3. **Independent P₈ verification:** The fixed-point interval certificate using Python integer arithmetic, the `mpmath.iv` cross-checks for q = 9 and q = 20, and the comparison of the three P₈ interval enclosures.

4. **Arb certificates:** Interval certificates for all seventeen supplied sampling-time lists, together with supplementary direct matrix-exponential checks for q = 9, 20, 25, 27 and 28.

5. **Data consistency:** Consistency of the exact sampling-time lists and stored certificate metadata.

The direct matrix-exponential calculations are supplementary checks. The proofs of the existence results rely on the spectral moment reduction and the interval-certified linear systems.

---

## 2. Which Program Checks Each Mathematical Result?

| Mathematical result | Program | Verification |
|---|---|---|
| Theorem 1.1: Uniform average mixing on P₈ | `uam_certificate.py`, `p8_stdlib_certificate.py`, `crosscheck_mpmath.py` | Nonsingularity of the 17 × 17 matrix and strict positivity of its solution, checked using Arb, integer fixed-point intervals and `mpmath.iv`. |
| Theorem 1.2: Further certified paths | `uam_certificate.py`, `collect.py` | Exact frequency classes, interval-enclosed system entries, nonsingularity and positive weights for each supplied time list. |
| Example 3.2 and the q = 9 eigenvalue relation | `exact_checks.py` | Exact algebraic identities and integer-matrix rank calculations. |
| Remark 3.4: Parity collisions for q ≤ 200 | `collisions_check.py` | Exact algebraic equality of Bohr frequencies and comparison with Kang's obstruction list. |
| P₈ certificate and weight enclosures | `p8_stdlib_certificate.py`, `p8_report.py` | Exact rational times, interval enclosures, reported weights and agreement between implementations. |
| Certificate metadata for further paths | `collect.py` | Recomputed interval metadata for the supplied time lists. |
| Figures 1–4 | `make_figures.py` | Regeneration from `results.json` and `p8_report.json`. |

---

## 3. Computational Search Method

`search_times.py` uses a finite uniform time grid and a double-precision phase-I linear programme with column generation to locate candidate supports.

The grid spacing, upper time cutoff and initial random sample are search parameters.

`export_times.py` converts the selected grid points into integer numerators representing exact rational sampling times.

The search procedure is not a proof of existence. A numerical residual below the search tolerance only identifies an approximate candidate.

The subsequent interval-certification procedure reconstructs the linear system from the exact rational sampling times and independently verifies nonsingularity and strict positivity of the solution.

The search may fail if the selected grid or time cutoff is inadequate. Such a failure does not establish non-existence.

The supplied `times/` directory already contains the exact rational time lists used in this research. Re-running the search is not necessary to verify the existing results.

---

## 4. Repository Structure

| File or directory | Purpose |
|---|---|
| `uam_certificate.py` | Exact frequency grouping, Arb matrix construction, interval certification and supplementary direct checks. |
| `p8_stdlib_certificate.py` | Independent P₈ certificate using Python integer fixed-point interval arithmetic and outward rounding. |
| `crosscheck_mpmath.py` | Independent interval linear-system checks using `mpmath.iv`. |
| `collisions_check.py` | Exact parity-collision classification over a finite range of moduli. |
| `exact_checks.py` | Exact algebraic identities and finite rank calculations. |
| `collect.py` | Recomputes certificate metadata for the supplied time lists. |
| `p8_report.py` | Produces P₈ frequency information, weight enclosures and interval-width comparisons. |
| `verify_direct_bounds.py` | Supplementary rigorous direct matrix-exponential checks. |
| `check_manuscript_data.py` | Checks sampling-time and stored certificate consistency. |
| `search_times.py` | Heuristic search for candidate sampling-time supports. |
| `export_times.py` | Converts candidate search outputs into exact rational time lists. |
| `make_figures.py` | Regenerates the four research figures. |
| `print_environment.py` | Reports the software environment used for verification. |
| `verify_all.sh` | Runs the verification suite. |
| `verify_log.txt` | Records a previous complete verification run. |
| `LOCAL_VERIFICATION_STATUS.txt` | Records checks performed on the December 2026 packaging revision and outstanding environment limitations. |
| `SHA256SUMS.txt` | SHA-256 checksums for package integrity. |
| `results.json` | Certificate metadata for the supplied certified paths. |
| `p8_report.json` | Detailed P₈ certificate metadata. |
| `times/` | Exact integer numerators mⱼ representing sampling times tⱼ = mⱼ/100. |
| `figs/` | Four PDF figures generated from the computational results. |

---

## 5. Figures

The four research figures can be regenerated using:

```bash
python3 make_figures.py
```

The script reads the stored certificate metadata and generates:

| Figure | Description | Output |
|---|---|---|
| Figure 1 | Status of the moduli 3 ≤ q ≤ 64 | `figs/fig_status.pdf` |
| Figure 2 | The 28 pairs for q = 9 and their 16 frequency classes | `figs/fig_classes_q9.pdf` |
| Figure 3 | The P₈ certificate: sampling times and weights | `figs/fig_p8_certificate.pdf` |
| Figure 4 | Smallest certified weight and largest sampling time against q | `figs/fig_scales.pdf` |

The figure-generation script requires Matplotlib and SymPy.

---

## 6. Reproducibility and Numerical Certification

All sampling times supplied with this research are exact rational numbers of the form

\[
t_j = \frac{m_j}{100},
\]

where the integer numerators are stored in the corresponding files in `times/`.

The floating-point weights generated during the heuristic search are not used in the proofs.

For each supplied time list, the verification programs reconstruct the relevant frequency system and use interval arithmetic to establish the required properties.

The P₈ certificate receives additional independent checks through:

- Python integer fixed-point interval arithmetic with outward rounding.
- Arb interval arithmetic.
- `mpmath.iv` interval arithmetic.

The agreement of these implementations provides an independent consistency check on the reported P₈ weights and numerical enclosures.

The SHA-256 manifest can be checked independently using:

```bash
sha256sum -c SHA256SUMS.txt
```

---

## 7. Running Individual Verification Programs

**P₈ fixed-point interval certificate**

```bash
python3 p8_stdlib_certificate.py
```

**Arb certificate for a supplied modulus**

```bash
python3 uam_certificate.py 9 times/times_q9.txt
```

**Supplementary direct matrix-exponential check**

```bash
python3 uam_certificate.py 9 times/times_q9.txt --direct
```

**Independent mpmath interval check**

```bash
python3 crosscheck_mpmath.py 20 times/times_q20.txt
```

**Exact parity-collision checks**

```bash
python3 collisions_check.py 200
```

**Exact algebraic checks**

```bash
python3 exact_checks.py
```

**P₈ certificate report**

```bash
python3 p8_report.py
```

**Certificate metadata collection**

```bash
python3 collect.py
```

**Data consistency checks**

```bash
python3 check_manuscript_data.py
```

**Software environment**

```bash
python3 print_environment.py
```

---

## 8. Scope of the Computational Claims

The numerical search identifies candidate sampling supports but does not establish the mathematical results.

The exact algebraic checks establish the stated finite identities and frequency classifications within their specified ranges.

The interval certificates establish nonsingularity of the relevant matrices and strict positivity of the associated solution weights for the supplied sampling-time lists.

The classification up to 63 vertices combines newly established certificates with previously established positive and negative criteria. It should not be interpreted as a proof of the corresponding classification for arbitrary path sizes.

The computational programs and exact rational time lists are provided to facilitate independent reproduction, verification and further investigation of the results.
