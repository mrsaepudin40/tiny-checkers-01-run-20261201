# tiny-checkers-01-run-20261201

A checkers engine in 4 KB of Python (MIT).

Bitboard alpha-beta with iterative deepening to a fixed node budget
(16,000 nodes/move), transposition table, history + killer ordering,
capture-only quiescence, and an eval of material (man 100, king 180)
plus piece-square terms and an endgame trade term. Deterministic:
no clock, no unseeded randomness — the same position always gets the
same move (verified: 1,404/1,404 live moves reproduced exactly).
