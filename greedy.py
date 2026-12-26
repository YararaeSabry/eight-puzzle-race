# greedy.py - Greedy Best-First Search: expand the smallest h(n) only.
import heapq
from problem import GOAL, neighbors, manhattan, build_path


def greedy(start):
    frontier = [(manhattan(start), 0, start)]  # (h, counter, board)
    parent = {start: None}     # also marks a board as visited
    counter = 1
    nodes = 0
    while frontier:
        _, _, state = heapq.heappop(frontier)
        nodes += 1
        if state == GOAL:
            return build_path(parent, state), nodes
        for nxt in neighbors(state):
            if nxt not in parent:
                parent[nxt] = state
                heapq.heappush(frontier, (manhattan(nxt), counter, nxt))
                counter += 1
    return None, nodes
