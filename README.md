# Tiny Checkers Engine

A checkers engine in under 4 KB of Python (stdlib only, deterministic),
built for the make.fun bounty
[The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).

![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/liuxianyang76-web/tiny-checkers-engine/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/liuxianyang76-web/tiny-checkers-engine/reward.svg)

32-square bitboards + negamax with alpha-beta pruning, a transposition
table, capture-first ordering and capture quiescence, on a fixed
30,000-node budget. Entry: `main.py`, MIT licensed.
