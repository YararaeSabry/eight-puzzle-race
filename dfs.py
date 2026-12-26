# dfs.py - Depth-First Search: go deep first, path can be very long.
from problem import GOAL, neighbors, build_path


def dfs(start):
    frontier = [start]         # LIFO stack: newest board first
    parent = {start: None}     # also marks a board as visited
    nodes = 0
    while frontier:
        state = frontier.pop()
        nodes += 1
        if state == GOAL:
            return build_path(parent, state), nodes
        for nxt in neighbors(state):
            if nxt not in parent:
                parent[nxt] = state
                frontier.append(nxt)
    return None, nodes
