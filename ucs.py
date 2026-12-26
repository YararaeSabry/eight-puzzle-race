# ucs.py - Uniform Cost Search: always expand the cheapest g(n) first.
import heapq
from problem import GOAL, neighbors, build_path


def ucs(start):
    frontier = [(0, 0, start)]  # (g, counter, board); counter breaks ties
    parent = {start: None}
    cost = {start: 0}           # best known g for each board
    done = set()
    counter = 1
    nodes = 0
    while frontier:
        g, _, state = heapq.heappop(frontier)
        if state in done:       # old, more expensive copy
            continue
        done.add(state)
        nodes += 1
        if state == GOAL:
            return build_path(parent, state), nodes
        for nxt in neighbors(state):
            new_g = g + 1       # every move costs 1
            if nxt not in cost or new_g < cost[nxt]:
                cost[nxt] = new_g
                parent[nxt] = state
                heapq.heappush(frontier, (new_g, counter, nxt))
                counter += 1
    return None, nodes
