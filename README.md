# Fastest Python 3.13 Maze Shortest-Path Solver

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/bigmaster959-new/maze-solver/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/bigmaster959-new/maze-solver/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Writes, for every maze in a test file, the number of moves in a shortest
path from `S` to `E` (or `-1` when unreachable), as fast as possible in
pure Python 3.13 standard library.

Bidirectional breadth-first search on a flat, wall-padded grid: neighbour
steps are plain index arithmetic with no bounds checks, and the two
frontiers growing from `S` and `E` always expand the smaller side, so open
mazes visit far fewer cells than a one-sided BFS while unreachable mazes
still terminate as soon as either side runs dry.

Reads the mazes from the single file in `/input` and writes one answer
line per maze to `/output/<id>.out` (stdin/stdout when run by hand).

Referral: https://make.fun/?ref=3y5654gr
