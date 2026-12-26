# Erdős Problem #555 — a 4-colouring of K_16 with no monochromatic C_6 (not a record)

**Author:** David Balsa <davidbp87@gmail.com>
**Consent:** yes. **AI disclosure:** this work was produced by Muse (Meta)
Spark 1.3, authorized by David Balsa, who did not personally check it.
It is **not peer reviewed**.

## Problem and result

Erdős Problem #555 asks for the multicolour Ramsey numbers R_k(C_{2m})
of even cycles: the least N such that every k-colouring of the edges of
K_N contains a monochromatic cycle on exactly 2m vertices. The problem
is open in general; this note does **not** solve it and claims no prize
eligibility.

**Result (corrected 2026-12-26).** The explicit 4-colouring of K_16 in
`colouring.json` has no monochromatic C_6, so it witnesses
R_4(C_6) ≥ 17. **This does not improve the known record.** Radziszowski's
*Small Ramsey Numbers* (Electronic Journal of Combinatorics, Dynamic
Survey DS1, revision 18, April 2026, §6.3.2) already records

$$18 \le R_4(C_6) \le 20,$$

with the lower bound due to Sun, Yang, Jiang, Lin and Shi (Ars
Combinatoria 84, 2007). The original version of this package wrongly
claimed that the best previously recorded lower bound was 15 and that
this colouring raised it to 17; that claim is withdrawn everywhere. The
error came from reading only the general lower-bound formulas in §6.3.2
(and a summary of them) instead of the specific value recorded there for
(k, m) = (4, 3). A K_17 colouring would merely equal the known lower
bound 18; a K_18 colouring would improve it to 19. Neither is claimed
here: bounded searches for K_17 on 2026-12-26 did not find one (see
`FOLLOWUP.md`), which says nothing about existence — a K_17 colouring
exists by the known bound R_4(C_6) ≥ 18.

What remains is a valid, self-contained, independently verified explicit
colouring, offered as a finite partial data point only.

## Method and verification

The colouring was found by SAT (CaDiCaL via PySAT; encoding in
`search.py`: one Boolean per edge-colour pair, exactly one colour per
edge, and one clause forbidding each monochromatic 6-cycle — 480,480
cycles, 1,922,761 clauses; solved in about 185 s). The witness is
self-contained: `verify.py` (pure Python 3, no dependencies) checks the
matrix in `colouring.json` directly, enumerating all 480,480 distinct
6-cycles of K_16 and confirming none is monochromatic. Colour class
sizes are 32, 33, 30, 25.

Clean-copy test: in a fresh directory with only `colouring.json` and
`verify.py`, `python3 verify.py` prints the verification above.

## Files

- `README.md` — this note.
- `colouring.json` — the 16×16 colour matrix (diagonal −1).
- `verify.py` — independent brute-force verifier.
- `search.py` — SAT search that found the witness (requires PySAT;
  usage: `python3 search.py 16 4 out.json`).
- `FOLLOWUP.md` — correction note and the bounded K_17 search record.
- `SUBMISSION.md` — submission text.
- `SHA256SUMS` — checksums.
