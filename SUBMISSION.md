# Submission — Erdős problem #1010

Finite computational partial result for Erdős problem #1010: for
t<⌊n/2⌋, every n-vertex graph with ⌊n²/4⌋+t edges has at least
t⌊n/2⌋ triangles (Lovász–Simonovits; Nikiforov–Khadzhiivanov). This package
does **not** solve the problem (already solved) and claims no prize; it
tabulates the exact minimum triangle count T(n,t) for small n, including
t at and beyond the theorem's range.

## Results

**Exhaustive, all graphs, n≤8** (`exhaustive8.c`, 2^28 graphs at n=8;
min triangles by edge count in exhaustive8.txt). In particular
T(8,t)=0,4,8,12,15,18,23,28 for t=0..7 (edges 16+t), confirming
t⌊n/2⌋ for t<4 and showing it first fails at t=4 (15<16).

**MILP (HiGHS), n=9..12, t≥⌊n/2⌋** (results1010.jsonl, with witness
graphs). Status 0 = solver-proved optimal; status 1 = 120 s timeout,
witness is an upper bound on T(n,t) only, **not** exact.

| n | t values | T(n,t) / witness bound | status |
|---|---|---|---|
| 9 | 4,5,6,7,8 | 16, 20, 24, 27, 33 | all exact |
| 10 | 5,6,7,8,9 | ≤24, ≤28, ≤32, 36, 42 | exact only t=8,9 |
| 11 | 5,6,7,8 | ≤25, ≤30, ≤36, ≤40 | witnesses only |
| 12 | 6,7,8,9 | ≤35, ≤42, ≤46, ≤52 | witnesses only |

Note T(9,7)=27<28=7·4 and T(9,8)=33>32: beyond the theorem range the
minimum can fall below t⌊n/2⌋, and the naive bipartite-plus-edges
construction is not always optimal or even attainable as a bound.

Novelty: no exact small-n table of this form was located in searches on
2026-12-25 (OEIS searched, no min-triangles sequence located;
erdosproblemaday page for #1010 stated no submission received; no
December-2026 Zenodo/DataCite claim located in dated searches that day — a
dated search, not a priority proof). The problem is not untouched: it is
proved and Lean-formalised.

## Method

Exhaustive enumeration for n≤8 in C (adjacency bitmasks, triangle count by
common-neighbour popcounts). For n≥9, MILP: binary edge variables, triangle
variables y_T ≥ x_ab+x_ac+x_bc−2, fixed edge count, minimise Σy_T, with
degree-ordering symmetry breaking. Optimality where claimed is
solver-trusted (no certificate shipped; see ADVERSARIAL.md).

## Verification

`python3 verify.py` (stdlib) recomputes edge/triangle counts of every MILP
witness, brute-forces all graphs n≤7 in Python and compares with the C
exhaustive table, checks T(n,t)=t⌊n/2⌋ for t<⌊n/2⌋, n≤8, and
negative-controls witness tampering.

## Authorship and disclosure

- Submitted by: David Balsa <davidbp87@gmail.com>
- Consent to publish: yes.
- AI disclosure: this work was carried out with Muse (Meta) Spark 1.3.
  David Balsa authorized the work and did not personally check the mathematics.
- Peer review: none. This is an unrefereed computational partial result;
  it does not claim a complete solution of the problem or any prize.

Repository: https://github.com/davidbp87-droid/erdos-1010-min-triangles-mantel
