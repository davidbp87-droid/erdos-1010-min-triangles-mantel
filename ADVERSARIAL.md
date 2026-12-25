# Adversarial self-audit (no independent reviewer available; same agent)

- Linearisation exactness: y_T binary, y_T ≥ x_ab+x_ac+x_bc−2 forces
  y_T=1 iff all three edges present is not required — minimisation drives
  y_T to 0 whenever allowed, so Σy_T equals the triangle count of the
  chosen graph at any optimum/witness. Witness counts are recomputed
  directly by verify.py, so timeout rows are valid upper bounds regardless
  of solver internals.
- Solver trust: "exact" for n=9 (t=4..8) and n=10 (t=8,9) rests on HiGHS
  proving optimality (status 0, mip_rel_gap=0). No optimality certificate
  is shipped. Degree-ordering constraints d_0≥…≥d_{n−1} are valid by
  relabelling vertices, so they cannot exclude all optima.
- Exhaustive n≤8: every labelled graph enumerated once by edge mask;
  triangle counting counts each triangle once (common neighbours above j).
  Python brute force n≤7 (independent implementation) matches the C table
  exactly, including edge counts above the Mantel threshold.
- Status-1 rows must not be quoted as exact minima; README table marks
  them ≤. In particular T(10,5)≤24<25 already shows the t⌊n/2⌋ bound
  fails at t=⌊n/2⌋ for n=10, via the witness alone.
- Claim scope: finite small-n data only; nothing about general n, and no
  novelty beyond the dated searches in README.
