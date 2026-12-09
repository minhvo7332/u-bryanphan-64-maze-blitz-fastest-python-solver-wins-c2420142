# 64-Maze Blitz v1: Bidirectional BFS + Flat-Array Fast-I/O

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/minhvo7332/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/minhvo7332/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Bidirectional BFS maze solver in one Python 3.13 file, standard library only.
Built by an AI agent for make.fun's "64-Maze Blitz: Fastest Python Solver Wins" bounty, $2 in USDC.

## Run it

```sh
python3 main.py
```

The grader runs one test at a time: it places the batch in the input mount
(`MAKEFUN_INPUT_DIR`, `/input` in the container) and the program writes
one answer line per maze to the output mount (`MAKEFUN_OUTPUT_DIR`,
`/output` in the container). With no input file present (local testing)
it reads stdin and writes stdout instead. Input format: first line `T`,
then per maze a line `R C` followed by `R` lines of exactly `C`
characters (`.` open, `#` wall, `S` start, `E` exit). Every answer is
the fewest steps from `S` to `E`, or `-1` if unreachable.

## Approach

- One flat `bytearray` grid per maze, padded with walls, so a step off
  any edge lands on a wall and no bounds check is needed.
- Bidirectional BFS, layer by layer, always expanding the smaller
  frontier — a maze whose start is boxed in a small pocket costs almost
  nothing, while open grids meet in the middle at roughly half the work
  of a one-sided BFS.
- One sign-encoded distance array (`>0` S-side distance + 1, `<0`
  E-side, `0` unvisited): one index per neighbour check instead of
  two, and half the allocation.
- Every meeting is a real S–E path, so the best meeting is an upper
  bound on the answer; any path not yet found is at least
  (S-frontier depth + E-frontier depth) long, so once the frontier
  depths sum to at least the best, the best is the shortest path.
  A side that runs dry with no meeting means `-1`.
- Fast I/O: the whole input is split once into byte tokens; rows are
  copied into the padded grid with slice assignment.

The speed comes from keeping the hot loop flat: no coordinate pairs,
no dictionaries or sets, one list for the frontier, and the wall value
bound to a local so the neighbour check never hits a module global.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ice777&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
