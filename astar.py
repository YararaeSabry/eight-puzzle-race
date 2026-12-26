# astar.py - A* Search: f(n) = g(n) + h(n), optimal and guided.
import heapq
from problem import GOAL, neighbors, manhattan, build_path


def astar(start):
    frontier = [(manhattan(start), 0, start)]  # (f, counter, board)
    parent = {start: None}
    cost = {start: 0}           # best known g for each board
    done = set()
    counter = 1
    nodes = 0
    while frontier:
        _, _, state = heapq.heappop(frontier)
        if state in done:       # old, more expensive copy
            continue
        done.add(state)
        nodes += 1
        if state == GOAL:
            return build_path(parent, state), nodes
        for nxt in neighbors(state):
            new_g = cost[state] + 1
            if nxt not in cost or new_g < cost[nxt]:
                cost[nxt] = new_g
                parent[nxt] = state
                new_f = new_g + manhattan(nxt)  # f = g + h
                heapq.heappush(frontier, (new_f, counter, nxt))
                counter += 1
    return None, nodes
