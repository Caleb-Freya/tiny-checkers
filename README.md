# Tiny Checkers — a 4 KB Python checkers engine

Entry for the make.fun bounty “The strongest checkers engine in 4 KB of Python”
(`tiny-checkers-01-run-20261201`). The whole engine is `main.py` (3,860 bytes,
Python 3.13, standard library only). It plays 8×8 English draughts through the
bounty’s HTTP env protocol (`MAKEFUN_ENV_URL`).

## Design

- Four 32-bit bitboards (black/white men and kings) over the 32 dark squares.
- Negamax search with alpha-beta pruning, a transposition table, iterative
  deepening to a **fixed 12,500-node budget** (deterministic: no clock use, no
  randomness), capture quiescence and forced-move extension.
- Evaluation: material (man 100, king 150), byte-packed piece-square tables,
  king mobility. The search understands the 40-ply no-capture draw rule and
  the 400-ply cap.
- Every chosen move is filtered against the env’s `legal_moves` list.

## Verified locally

- Move generation cross-checked against an independent implementation on
  17,000+ positions: zero mismatches; always legal, deterministic across runs.
- 40–0 vs a random mover and 40–0 vs a greedy 1-ply mover (both colours).
- Two full practice trials against the official house ladder: 5 W – 15 D – 4 L
  each, ≈ Elo 1,100–1,200; average move ≈ 0.19 s (limit 10 s).

## License

MIT — see `LICENSE`.
