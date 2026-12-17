# Fastest Python 3.13 Maze Shortest-Path Solver

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=badge&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/gregorionainggolan8-tech/makefun-u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/rank.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=badge&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/gregorionainggolan8-tech/makefun-u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/reward.svg)](https://make.fun/c/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=badge&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

`main.py` reads the mazes in `/input/<id>.in` (blank line between mazes)
and writes one shortest-path length per maze to `/output/<id>.out`,
or -1 when the exit cannot be reached.

Algorithm: bidirectional breadth-first search, one whole level at a
time, always expanding the smaller frontier. Each maze is copied into
a bytearray padded with a wall border, so neighbour checks are plain
index offsets with no bounds tests; a distance list makes the meeting
point of the two searches exact. Wall-free grids and adjacent S/E are
answered directly with the Manhattan distance. Standard library only.
