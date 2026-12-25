# Erdős Problem #555 — R_4(C_6) ≥ 17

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

**Result.** R_4(C_6) ≥ 17, witnessed by the explicit 4-colouring of
K_16 in `colouring.json` with no monochromatic C_6.

## Context and novelty

General lower bounds recorded in Radziszowski's *Small Ramsey Numbers*
(DS1.18, April 2026, §6.3.2), as summarized in the erdosproblemaday
submission on #555 verified 2026-12-23, give for (k, m) = (4, 3):

- 2(k−1)(m−1)+2 = 14 (Sun–Yang–Xu–Li 2006);
- (k+1)m−1 = 14 for even k (Dzido–Nowik–Szuca 2005);
- that submission's Theorem A improves the first to
  2(k−1)(m−1)+3 = 15, and its Theorem B gives 14 for this case.

So the best previously recorded lower bound we found for R_4(C_6) is 15;
the colouring here raises it to 17. (For comparison R_3(C_6) = 12 is
classical.) Searches on 2026-12-25 (erdosproblems.com/555 status open;
erdosproblemaday #555 submissions, including the 2026-12-23 verified
general-bounds submission, whose examples list R_4(C_8) ≥ 23,
R_4(C_12) ≥ 33, R_5(C_10) ≥ 38, R_6(C_12) ≥ 57 but not R_4(C_6);
Zenodo/DataCite December 2026 records on #555, which concern
affine-plane extensions for R_{2m}(C_{2m})) found no R_4(C_6) ≥ 17
claim and no exact value. Historical priority is not claimed beyond
these checks: a witness may exist in the literature or in Ramsey-number
tables not indexed by the searches above.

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
- `SUBMISSION.md` — submission text.
- `SHA256SUMS` — checksums.
