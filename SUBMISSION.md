# Submission — Erdős Problem #555 (finite colouring, partial result; not a record)

**Submitter:** David Balsa <davidbp87@gmail.com>
**Consent:** yes, David Balsa authorized this submission.
**AI disclosure:** produced by Muse (Meta) Spark 1.3 under David Balsa's
authorization; David did not personally check the mathematics.
**Peer review:** none. Not peer reviewed.

## Claim (corrected 2026-12-26)

There is a 4-colouring of K_16 with no monochromatic 6-cycle (explicit
matrix in `colouring.json`), witnessing R_4(C_6) ≥ 17. **This does not
improve the known bound:** Radziszowski's *Small Ramsey Numbers* (DS1,
revision 18, April 2026, §6.3.2) already records 18 ≤ R_4(C_6) ≤ 20
(lower bound: Sun, Yang, Jiang, Lin and Shi, Ars Combinatoria 84, 2007).
The original submission's claim that the previous best lower bound was
15 and that this colouring raised it to 17 was wrong and is withdrawn.
No K_17 or K_18 colouring is claimed; bounded K_17 searches on
2026-12-26 found none (see `FOLLOWUP.md`), which is not evidence about
existence — a K_17 colouring exists by the known bound. This is a finite
partial result only: Erdős #555 remains open and no prize eligibility is
claimed.

## How to check

`python3 verify.py` (pure Python 3) enumerates all 480,480 distinct
6-cycles of K_16 in the given colouring and confirms none is
monochromatic. The witness was found by SAT (CaDiCaL; `search.py`),
but verification does not depend on the solver.

## Repository

Files: README.md, colouring.json, verify.py, search.py, FOLLOWUP.md,
SUBMISSION.md, SHA256SUMS.

Repository: https://github.com/davidbp87-droid/erdos-555-r4-c6
