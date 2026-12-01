# Tiny Checkers — strongest checkers engine in 4 KB of Python

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ASEP9929/makefun-tiny-checkers-01-run-20261201-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ASEP9929/makefun-tiny-checkers-01-run-20261201-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Entry for [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201)
on make.fun: the strongest checkers engine in 4 KB of Python.

`main.py` (4,077 bytes, Python 3.13 stdlib only) is the whole engine. It plays
English draughts through the env at `MAKEFUN_ENV_URL`: alpha-beta search with
PVS, quiescence through forced captures, transposition table with bound
flags, killer moves and a history heuristic, iterative deepening to a fixed
node budget (16,000 nodes/move, halved from 32,000 so the trial finishes
inside its 360 s clock, deterministic — no wall clock, no unseeded
randomness). Evaluation: material (man 100, king 165) plus progressive
piece-square terms and an endgame scaling term.

Local practice grades (`grade-local --driver process`): trial 0 Elo 1233,
3-trial mean Elo 1198 (90% interval 1137–1259), W/D/L 3.3/15/5.7 per trial.

Revision (node budget 16,000, depth-start threshold 50% of budget): trial 0
Elo 1157, W7 D13 L4, 2,236 spare plies, all 24 games finished. The 32,000-node
build lost 12 of 24 games on time under load — the clock ran out around game
13 — so the budget was halved to finish the trial inside its 360 s clock.
Determinism re-verified after the revision: identical move and node count on
repeat calls from the start position.

## License

MIT. See `LICENSE`.
