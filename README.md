# UAM-in-Quantum-Walk

Uniform average mixing on paths -- preprint and certificates
Author: Shourya Viren, University of Manchester (shourya.viren@student.manchester.ac.uk)
=====================================================================

TO CHECK THE RESULTS, RUN ONE FILE:      sh verify_all.sh
  needs:  python3 (>=3.9) and   pip install python-flint mpmath
  time:   roughly 10-20 minutes in total (most of it is step 7)
  ends with the line  ALL CHECKS PASSED ; any failure stops with an error message.
  verify_log.txt is the output of one complete run (it begins with the software versions).
  SHA256SUMS.txt lists checksums of all source files; verify_all.sh checks them first.

See CODE_GUIDE.md for which script produces which figure, table and statement of the paper.

Files
  p8_uam_preprint.tex / .pdf   the paper (pdflatex; amsart, geometry, amsmath, amssymb, mathtools, booktabs, graphicx, hyperref)
  figs/*.pdf                   the four figures
  verify_all.sh                runs all checks below
  uam_certificate.py           rigorous Arb certificate for any q;  --direct adds a matrix-exponential check
  p8_stdlib_certificate.py     P_8 certificate with the Python standard library only (output: p8_stdlib_output.txt)
  crosscheck_mpmath.py         second interval library (mpmath.iv), for small q
  collisions_check.py          exact parity-collision test, 3<=q<=200 (matches Kang's list)
  exact_checks.py              exact algebraic checks (Example 3.2, q=9 relation, independence for q<=120)
  p8_report.py                 data for Table 3 and Appendix A of the paper (writes p8_report.json)
  times/times_q*.txt           certified time lists: integers m_j, t_j = m_j/100
  results.json                 certification output used for the paper's tables
  print_environment.py         prints the software versions
  search_times.py, export_times.py   heuristic search that produced the times, and its conversion to times/*.txt
                               (NOT needed for verification; need numpy, scipy)
  collect.py, gen_tex.py, make_figures.py, paper_template.tex
                               regenerate results.json, the paper's tables and figures (need sympy, matplotlib)
