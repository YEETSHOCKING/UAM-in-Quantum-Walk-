PAPER AND REPOSITORY

Preprint: https://arxiv.org/abs/2612.12347
Repository: https://github.com/YEETSHOCKING/UAM-in-Quantum-Walk/

Uniform average mixing on paths
Author: Shourya Viren
Affiliation: Department of Physics and Astronomy, University of Manchester, United Kingdom
Email: shourya.viren@student.manchester.ac.uk
Manuscript date: December 2026

This archive contains the LaTeX source for the manuscript, its figures, exact
rational time lists, and the verification programs for the finite results.

ARXIV SOURCE

The main file is p8_uam_preprint.tex. The four PDF figures used by the
manuscript are in figs/. The source is intended to be compiled with pdfLaTeX.
Run pdflatex twice on p8_uam_preprint.tex to resolve all cross-references.
The compiled PDF is not included in this source archive; arXiv builds it from
the submitted source files.

REPRODUCIBILITY

Requirements for the full verification suite:
  Python 3.9 or later
  python-flint 0.9.0 (FLINT 3.6.0, including Arb)
  mpmath 1.3.0
  pdflatex

Run from this directory:
  sh verify_all.sh

A successful full run ends with:
  ALL CHECKS PASSED

The script checks the SHA-256 manifest, exact frequency classes and
parity-collision results, algebraic identities, interval certificates,
rational time lists, certificate metadata, and the LaTeX source.
The numerical search is not needed to verify the results. The exact rational
time lists are included. The floating-point search weights are not used in
the proofs; each certificate is rebuilt and checked with interval arithmetic.

The supplied verify_log.txt records a previous complete run of the verification
suite. The current packaging revision changes only the manuscript date,
author affiliation/contact details, and two short prose formulations. The
mathematical statements, numerical certificates, numerical verification
programs, and time lists are unchanged. The manuscript-data consistency
script was extended to check the updated date and affiliation as well. See
LOCAL_VERIFICATION_STATUS.txt for checks performed on this revision and the
limits of the current environment.

CONTENTS

  p8_uam_preprint.tex        Main LaTeX manuscript.
  figs/                      Four PDF figures used by the manuscript.
  times/                     Exact integer numerators m_j, with t_j=m_j/100.
  uam_certificate.py         Exact frequency grouping and Arb certificates.
  p8_stdlib_certificate.py   Independent fixed-point interval certificate.
  crosscheck_mpmath.py       mpmath.iv interval cross-checks.
  collisions_check.py        Exact parity-collision checks.
  exact_checks.py            Exact algebraic identities and rank checks.
  check_manuscript_data.py   Checks manuscript data, contact details and tables.
  collect.py, p8_report.py   Recompute certificate metadata.
  verify_direct_bounds.py    Supplementary rigorous matrix-exponential checks.
  search_times.py            Heuristic search for candidate supports; not a proof.
  export_times.py             Converts search output to exact time numerators.
  make_figures.py             Regenerates the four figures.
  results.json, p8_report.json  Certificate metadata.
  CODE_GUIDE.md               Map from paper statements to verification programs.
  verify_all.sh               Full verification command.
  verify_log.txt              Output of a previous complete verification run.
  SHA256SUMS.txt              Checksums of the source and data files.
