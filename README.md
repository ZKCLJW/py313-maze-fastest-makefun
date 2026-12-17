# Fastest Python 3.13 Maze Shortest-Path Solver

An entry for the make.fun competition **Fastest Python 3.13 Maze Shortest-Path Solver** (`u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447`).

`main.py` reads the mazes from the sole `/input/<id>.in` file and writes one shortest-path length per maze to `/output/<id>.out`, using `-1` when the exit is unreachable. Mazes with no walls are answered directly by Manhattan distance. Other mazes are searched from both ends at once, one level at a time, always expanding the smaller frontier over a wall-padded byte grid, so edge moves never wrap and the search stops as soon as the two fronts meet.

Python 3.13 standard library only; no network; deterministic.

## License

MIT

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/ZKCLJW/py313-maze-fastest-makefun/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/ZKCLJW/py313-maze-fastest-makefun/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
