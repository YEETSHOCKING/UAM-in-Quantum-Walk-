# Code Guide

**Research:** *Uniform Average Mixing on Paths: Computer-Assisted Certificates and Classification up to 63 Vertices*  
**Author:** S. Viren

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
