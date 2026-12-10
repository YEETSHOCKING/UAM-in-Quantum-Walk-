================================================================================
                 UNIFORM AVERAGE MIXING ON PATHS
          COMPUTATIONAL CERTIFICATES AND REPRODUCIBILITY
================================================================================

Research paper
--------------
Uniform Average Mixing on Paths: Computer-Assisted Certificates and
Classification up to 63 Vertices

Author:       Shourya Viren
Affiliation:  Department of Physics and Astronomy
              University of Manchester, United Kingdom

Preprint:     https://arxiv.org/abs/2612.12347
Repository:   https://github.com/YEETSHOCKING/UAM-in-Quantum-Walk/


1. ABOUT THIS REPOSITORY
------------------------

This repository provides the computational materials supporting the study of
uniform average mixing in continuous-time quantum walks on path graphs.

It includes:

  * Exact rational sampling-time lists.
  * Interval-arithmetic certificate implementations.
  * Exact algebraic and frequency-collision checks.
  * Certificate metadata and supporting numerical reports.
  * Scripts for regenerating the research figures.
  * A heuristic search procedure for discovering candidate sampling times.

The computational search is used only to identify candidate sampling supports.
It is not part of the proofs. The existence certificates are checked separately
using exact rational input data and rigorous interval arithmetic.


2. MAIN RESULTS SUPPORTED BY THE CODE
-------------------------------------

The computational package supports the following finite results:

  * A 17-point certificate for uniform average mixing on P_8.
  * Further certified path cases, using the exact sampling-time lists supplied
    in the times/ directory.
  * Exact frequency-class and parity-collision checks over finite ranges.
  * Algebraic identities and finite rank calculations used in the analysis.
  * Independent interval-arithmetic checks of the P_8 certificate.

The classification up to 63 vertices combines the newly certified cases with
previously established positive and negative criteria. The finite computation
does not establish a classification for arbitrary path sizes.


3. REPOSITORY CONTENTS
----------------------

Core verification
  uam_certificate.py
      Arb-based frequency grouping, matrix construction and interval
      certification. Also provides supplementary direct checks.

  p8_stdlib_certificate.py
      Independent P_8 certificate using Python integer fixed-point interval
      arithmetic and outward rounding.

  crosscheck_mpmath.py
      Independent interval linear-system checks using mpmath.iv.

  collisions_check.py
      Exact parity-collision classification over a finite range of moduli.

  exact_checks.py
      Exact algebraic identities and finite rank calculations.

  verify_direct_bounds.py
      Supplementary rigorous direct matrix-exponential checks.

Certificate data and reports
  times/
      Exact integer numerators m_j defining sampling times t_j = m_j/100.

  results.json
      Certificate metadata for the supplied certified paths.

  p8_report.json
      Detailed P_8 certificate metadata.

  p8_stdlib_output.txt
      Stored output of the independent standard-library P_8 certificate.

  collect.py
      Recomputes certificate metadata from the supplied time lists.

  p8_report.py
      Produces P_8 frequency information, weight enclosures and interval-width
      comparisons.

Figures and supporting tools
  figs/
      Four PDF research figures.

  make_figures.py
      Regenerates the figures from results.json and p8_report.json.

  search_times.py
      Heuristic search for candidate sampling-time supports. Search output is
      not a proof.

  export_times.py
      Converts candidate search output into exact rational time lists.

  print_environment.py
      Reports the software environment used for verification.

  SHA256SUMS.txt
      SHA-256 checksums for package integrity.

  CODE_GUIDE.md
      Detailed guide to the verification programs, computational workflow and
      research-data organisation.


4. SOFTWARE REQUIREMENTS
------------------------

The interval-verification programs require:

  * Python 3.9 or later
  * python-flint 0.9.0 (FLINT 3.6.0, including Arb)
  * mpmath 1.3.0

Install the principal dependencies with:

  python3 -m pip install python-flint==0.9.0 mpmath==1.3.0

The figure-generation script additionally requires:

  * Matplotlib
  * SymPy

Install these with:

  python3 -m pip install matplotlib sympy


5. RUNNING THE VERIFICATION PROGRAMS
------------------------------------

Run individual checks from the repository root.

P_8 fixed-point interval certificate:

  python3 p8_stdlib_certificate.py

Arb certificate for q = 9:

  python3 uam_certificate.py 9 times/times_q9.txt

Supplementary direct matrix-exponential check:

  python3 uam_certificate.py 9 times/times_q9.txt --direct

Independent mpmath interval check for q = 20:

  python3 crosscheck_mpmath.py 20 times/times_q20.txt

Exact parity-collision checks through q = 200:

  python3 collisions_check.py 200

Exact algebraic checks:

  python3 exact_checks.py

P_8 certificate report:

  python3 p8_report.py

Recompute certificate metadata:

  python3 collect.py

Report the software environment:

  python3 print_environment.py


6. REGENERATING THE FIGURES
---------------------------

Run:

  python3 make_figures.py

The script generates the following files:

  Figure 1   figs/fig_status.pdf
             Status of the moduli 3 <= q <= 64.

  Figure 2   figs/fig_classes_q9.pdf
             The 28 pairs for q = 9 and their 16 frequency classes.

  Figure 3   figs/fig_p8_certificate.pdf
             The P_8 certificate, including sampling times and weights.

  Figure 4   figs/fig_scales.pdf
             Smallest certified weight and largest sampling time against q.


7. REPRODUCIBILITY AND CERTIFICATION
------------------------------------

All supplied sampling times are exact rational numbers of the form

                         t_j = m_j / 100,

where the integer numerators are stored in the corresponding files under
times/.

The floating-point weights produced during heuristic search are not used in
the proofs. For each supplied time list, the verification programs reconstruct
the relevant frequency system and use interval arithmetic to establish the
required properties.

The P_8 certificate is checked using three independent approaches:

  1. Python integer fixed-point interval arithmetic with outward rounding.
  2. Arb interval arithmetic.
  3. mpmath.iv interval arithmetic.

The agreement of these implementations provides an independent consistency
check on the reported P_8 weights and numerical enclosures.

Check the integrity of the distributed files with:

  sha256sum -c SHA256SUMS.txt


8. IMPORTANT VERIFICATION NOTE
------------------------------

The full verification shell script in the original research archive also
contains ancillary checks tied to manuscript-specific files. If this GitHub
repository is maintained without those files, that script must be decoupled
from those ancillary checks before it can serve as a standalone, one-command
verification workflow.

The mathematical verification programs listed in Section 5 can be run
individually with the dependencies specified above. A previous complete run
of the full suite is recorded in verify_log.txt; that historical log should
not be interpreted as a fresh run of a later repository revision.


9. CITATION
-----------

If you use the code, exact sampling-time lists or computational certificates,
please cite the associated research:

Shourya Viren, "Uniform Average Mixing on Paths: Computer-Assisted
Certificates and Classification up to 63 Vertices", arXiv:2612.12347 (2026).

Preprint: https://arxiv.org/abs/2612.12347

Please also retain the relevant attribution and references when adapting or
redistributing the research materials.


10. CONTACT
-----------

Shourya Viren
Department of Physics and Astronomy
University of Manchester
United Kingdom

Email: shourya.viren@student.manchester.ac.uk

================================================================================
