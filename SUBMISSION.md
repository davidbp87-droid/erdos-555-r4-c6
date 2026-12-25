# Submission — Erdős Problem #555 (finite lower bound, partial result)

**Submitter:** David Balsa <davidbp87@gmail.com>
**Consent:** yes, David Balsa authorized this submission.
**AI disclosure:** produced by Muse (Meta) Spark 1.3 under David Balsa's
authorization; David did not personally check the mathematics.
**Peer review:** none. Not peer reviewed.

## Claim

R_4(C_6) ≥ 17: there is a 4-colouring of K_16 with no monochromatic
6-cycle (explicit matrix in `colouring.json`).

The best lower bound we found previously recorded for this case is 15
(Theorem A of the erdosproblemaday #555 submission verified 2026-12-23,
improving the classical 14 of Sun–Yang–Xu–Li and Dzido–Nowik–Szuca, as
recorded in Radziszowski DS1.18 §6.3.2). This is a finite partial
result only: Erdős #555 remains open and no prize eligibility is claimed.

## How to check

`python3 verify.py` (pure Python 3) enumerates all 480,480 distinct
6-cycles of K_16 in the given colouring and confirms none is
monochromatic. The witness was found by SAT (CaDiCaL; `search.py`),
but verification does not depend on the solver.

## Caveats

Novelty checked 2026-12-25 against erdosproblems.com, erdosproblemaday
#555 submissions, and December 2026 Zenodo/DataCite records; no
R_4(C_6) ≥ 17 claim or exact value found. Priority beyond those checks
is not claimed.

## Repository

Proposed name: `erdos-555-r4-c6`. Files: README.md, colouring.json,
verify.py, search.py, SUBMISSION.md, SHA256SUMS.

Repository: https://github.com/davidbp87-droid/erdos-555-r4-c6
