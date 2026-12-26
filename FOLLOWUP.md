# Follow-up — Erdős #555 (2026-12-26)

Reviewer verdict on the original submission: PARTIAL. The colouring is
valid but does not improve the record: Radziszowski's *Small Ramsey
Numbers* (Electronic Journal of Combinatorics, Dynamic Survey DS1,
revision 18, April 2026, §6.3.2) already records 18 ≤ R_4(C_6) ≤ 20,
with the lower bound due to Sun, Yang, Jiang, Lin and Shi (Ars
Combinatoria 84, 2007). A K_17 colouring would only equal the known
lower bound 18; a K_18 colouring would beat it (giving ≥ 19).

## Correction

The original package claimed the best previously recorded lower bound was
15 and that the K_16 colouring raised it to 17. That was wrong — it came
from reading the general lower-bound formulas in §6.3.2 (14 from
Sun–Yang–Xu–Li / Dzido–Nowik–Szuca, 15 from a general improvement)
instead of the specific recorded value for (k, m) = (4, 3). The claim of
improvement/record has been withdrawn in README.md and SUBMISSION.md,
which now cite Radziszowski DS1.18 §6.3.2 and state plainly that this is
not a record. (Also fixed: `verify.py`'s docstring said K_15; the
colouring is K_16.)

The colouring itself stands as verified: `python3 verify.py` enumerates
all 480,480 distinct 6-cycles of K_16 and confirms none is
monochromatic (colour class sizes 32, 33, 30, 25).

## Bounded K_17 search attempt (2026-12-26)

A K_17 colouring was attempted within a bounded budget and **not found**.
This says nothing about existence — one exists by the known bound
R_4(C_6) ≥ 18 — and no non-existence claim is made.

- **SAT:** encoding with one Boolean per edge-colour pair (544 variables),
  exactly-one-colour clauses, one clause per monochromatic 6-cycle
  (742,560 cycles, 2,971,283 clauses), plus symmetry breaking (colour of
  edge 0–1 fixed; colours of edges from vertex 0 non-decreasing).
  CaDiCaL 3.1.1 timed out at 900 s (default profile) and at 600 s
  (`--sat` profile) without a result.
- **Heuristic local search:** focused simulated annealing on the number
  of monochromatic C_6 (moves recolour an edge of a random monochromatic
  cycle, exact delta maintained incrementally), seeded from the K_16
  colouring plus a random 17th vertex. Several runs of 300k–600k moves
  reached best costs of 3–5 monochromatic 6-cycles (best: 3), never 0.
  Two further runs seeded from a cost-3 colouring also timed out without
  reaching 0.

No K_17 (or K_18) colouring is included, because none was found and
independently verified in this budget.

## Limits (unchanged)

Finite partial result only. Erdős #555 remains open; no complete solution
and no prize claim.

Submitter: David Balsa <davidbp87@gmail.com>. Consent: yes.
AI disclosure: produced by Muse (Meta) Spark 1.3 under David Balsa's
authorization; David did not personally check the mathematics.
Not peer reviewed.
