# problem.py - The 8-puzzle problem: start, goal, moves, and heuristic.
import time

# The board is one tuple of 9 numbers, read row by row. 0 = empty tile.
START = (1, 2, 0,
         4, 8, 3,
         7, 6, 5)
GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


def neighbors(state):
    """All boards we can reach by sliding one tile into the empty space."""
    zero = state.index(0)
    row, col = divmod(zero, 3)
    result = []
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):  # up, down, left, right
        new_row, new_col = row + dr, col + dc
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            board = list(state)
            j = new_row * 3 + new_col
            board[zero], board[j] = board[j], board[zero]
            result.append(tuple(board))
    return result


def manhattan(state):
    """h(n): total distance of every tile from its goal place."""
    total = 0
    for i, value in enumerate(state):
        if value != 0:
            goal_i = value - 1
            total += abs(i // 3 - goal_i // 3) + abs(i % 3 - goal_i % 3)
    return total


def build_path(parent, state):
    """Follow the parent links from the goal back to the start."""
    path = [state]
    while parent[state] is not None:
        state = parent[state]
        path.append(state)
    path.reverse()
    return path


def run_algorithm(func, start):
    """Run one algorithm and collect its path, nodes, moves, and time."""
    t0 = time.perf_counter()
    path, nodes = func(start)
    return {"path": path, "nodes": nodes,
            "moves": len(path) - 1 if path else 0,
            "time": time.perf_counter() - t0}
