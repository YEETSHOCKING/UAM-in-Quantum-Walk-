#!/bin/sh
# Full verification of every claim backed by computation.  Run from this directory:   sh verify_all.sh
# Requirements: python3 (>=3.9), and   pip install python-flint mpmath
# Any failed check stops the script with an error; success ends with "ALL CHECKS PASSED".
set -e
python3 -c "import flint, mpmath" 2>/dev/null || { echo "Please run: pip install python-flint mpmath"; exit 1; }
echo "[0/7] environment and file integrity"
python3 print_environment.py
if command -v sha256sum >/dev/null 2>&1 && [ -f SHA256SUMS.txt ]; then sha256sum -c --quiet SHA256SUMS.txt && echo "SHA-256 checksums OK"; fi
echo "[1/7] exact parity-collision test for 3<=q<=200 (matches Kang's list; R=floor(N^2/4))"
python3 collisions_check.py 200
echo "[2/7] exact algebraic statements (Example 3.2, q=9 relation, independence for q<=120)"
python3 exact_checks.py
echo "[3/7] P_8 with the Python standard library only (integer interval arithmetic)"
python3 p8_stdlib_certificate.py > p8_stdlib_output.txt
sed -n '3p' p8_stdlib_output.txt | cut -c1-120
echo "[4/7] second interval library (mpmath.iv): P_8 and P_19"
python3 crosscheck_mpmath.py 9 times/times_q9.txt
python3 crosscheck_mpmath.py 20 times/times_q20.txt
echo "[5/7] data of Table 3 and Appendix A (agreement of the three implementations)"
python3 p8_report.py
echo "[6/7] Arb certificate + direct rigorous matrix-exponential check: P_8 and P_19"
python3 uam_certificate.py 9 times/times_q9.txt --direct
python3 uam_certificate.py 20 times/times_q20.txt --direct
echo "[7/7] Arb certificate for every certified modulus (several minutes)"
for f in times/times_q*.txt; do
  q=$(echo "$f" | sed 's/.*q\([0-9]*\)\.txt/\1/')
  python3 uam_certificate.py "$q" "$f" | sed -n '1p;3p'
done
echo "ALL CHECKS PASSED"
