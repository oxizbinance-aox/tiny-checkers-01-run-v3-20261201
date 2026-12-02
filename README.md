[![tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/oxizbinance-aox/tiny-checkers-01-run-v3-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/oxizbinance-aox/tiny-checkers-01-run-v3-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

# Tiny Checkers v3

A checkers engine in a single `main.py` (standard library only, under
4,096 bytes) for the [tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201)
bounty on make.fun. It plays 8x8 English draughts in the OpenSpiel
dialect — Black first, compulsory captures, multi-jumps, crowning ends
the move, 40-ply no-capture and 400-ply draws — against the house
engines through the trial env.

v3 vs v2: (see BUILD-REPORT.md in the work dir for the measured changes —
every feature was tested in 80-game self-play at budget 2000 and confirmed
with the full 7-trial practice run before submitting).

## How it plays

- Negamax alpha-beta search with a transposition table, iterative
  deepening to depth 11, quiescence through captures, killer moves and
  a history heuristic.
- The search runs to a fixed node budget per depth, never a clock and
  never unseeded randomness, so every move is a pure function of the
  position and a scored trial replays exactly.
- Evaluation: material (man 100, king 175), flat man piece-square
  terms, king centralisation, a back-rank guard, and an endgame term
  that grows the material lead as pieces come off the board.
- Move generation was checked against the kit referee: perft
  7/49/302/1469 from the start and zero mismatches over 2,331+
  referee-checked positions.
