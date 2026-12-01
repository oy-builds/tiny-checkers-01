[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/oy-builds/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/oy-builds/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers

A complete English draughts engine in a single Python file under the
4,096-byte cap. It talks to the make.fun env over HTTP, parses each
32-square position it is served, and answers with a move chosen by
search rather than by the env's move list order.

## Approach

- Full legal move generation written from the rules: compulsory
  captures, forced multi-jumps with the same piece, men moving and
  capturing forward only, kings in all four diagonal directions, and
  crowning ending the move.
- Negamax alpha-beta search to a fixed depth, extended by a capture
  quiescence search so no leaf is ever evaluated in the middle of a
  forced capture sequence. The 40-ply no-capture draw is scored as a
  draw inside the search.
- Evaluation balances material (a king worth just under three men)
  against advancement, centre control, back-rank guards and king
  mobility toward the centre.
- Deterministic by construction: fixed depth, fixed move ordering, no
  clock and no randomness, so a replayed trial plays the same moves.
