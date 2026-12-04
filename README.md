# Syntecxhub Maze Solver — A* Search

## Project overview

This project uses the A* search algorithm to find a shortest route through a grid maze. It is a Python implementation prepared for the Syntecxhub AI internship project.

The maze is represented as a two-dimensional list. The search starts at `S`, aims for `G`, and avoids cells marked as walls.

## Maze symbols

| Symbol | Meaning |
| --- | --- |
| `S` | Start position |
| `G` | Goal position |
| `#` | Wall (blocked cell) |
| `.` | Open cell |

Movement is allowed in four directions: up, down, left, and right. Diagonal movement is not included.

## How A* works

A* ranks possible nodes using:

`f(n) = g(n) + h(n)`

- `g(n)` is the cost already spent to reach the node.
- `h(n)` estimates the remaining distance to the goal.
- `f(n)` combines the known cost and the estimate.

This project uses Manhattan distance for `h(n)`, because movement is limited to four directions:

`h(n) = abs(current_row - goal_row) + abs(current_column - goal_column)`

The `heapq` module provides a priority queue so the search can select a node with a low estimated total cost.

## Project file

- `maze_solver.py` — maze setup, neighbor checking, heuristic calculation, A* search, and path reconstruction.

## Run the project

Python 3 is required. The project uses only Python's standard library.

```bash
python maze_solver.py
```

## Example output

```text
Shortest path found:
[(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 3)]
Path length: 5
```

The path is displayed as `(row, column)` coordinates. The path length counts moves, not the number of cells in the route.

If the goal cannot be reached, the program displays:

```text
No path found.
```

## Learning goals

This project practices grid representation, neighbor validation, heuristic search, priority queues, tracking path costs, and reconstructing a route from parent links.

## Possible future improvements

- Visualize the maze and the final route.
- Allow a user to enter a custom maze.
- Show which nodes the algorithm explores.
- Compare A* with other search strategies.

## Author

Zahra Azimi
