# bfs.py - Breadth-First Search: level by level, shortest path.
from collections import deque
from problem import GOAL, neighbors, build_path


def bfs(start):
    frontier = deque([start])  # FIFO queue: oldest board first
    parent = {start: None}     # also marks a board as visited
    nodes = 0
    while frontier:
        state = frontier.popleft()
        nodes += 1
        if state == GOAL:
            return build_path(parent, state), nodes
        for nxt in neighbors(state):
            if nxt not in parent:
                parent[nxt] = state
                frontier.append(nxt)
    return None, nodes
