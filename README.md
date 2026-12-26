# 8-Puzzle — Search Algorithms Race

Five search algorithms race to solve the same 8-puzzle board, side by side:
**BFS, DFS, and UCS** (blind / uninformed) against **Greedy Best-First and A\***
(informed, using the Manhattan-distance heuristic). Each card animates its
solution and shows its time, expanded nodes, and path length, with medals for
the fastest, the fewest nodes, and the shortest path. Three charts compare
nodes, moves, and time on a log scale.

## Files

| File | What it does |
|---|---|
| `problem.py` | The problem itself: start board, goal board, possible moves, Manhattan heuristic `h(n)`, building the path, and timing a run. |
| `bfs.py` | Breadth-First Search — FIFO queue, level by level, shortest path. |
| `dfs.py` | Depth-First Search — LIFO stack, goes deep first, path can be very long. |
| `ucs.py` | Uniform Cost Search — always expands the cheapest `g(n)` first. |
| `greedy.py` | Greedy Best-First Search — expands the smallest `h(n)` only. |
| `astar.py` | A\* Search — expands the smallest `f(n) = g(n) + h(n)`. |
| `gui.py` | The race window (Tkinter): cards, RACE / Shuffle / Reset, speed, animation, charts. **Run this file.** |
| `Eight_Puzzle_Race_Code_Line_By_Line.pdf` | شرح الكود سطر بسطر بالعربي البسيط، بأرقام سطور مطابقة للفايلات. |
| `index.html` | The same race as a web page — open it in a browser, or publish it with GitHub Pages. |

## Run it

No installs needed — Tkinter comes with Python.

```
py -3.12 gui.py
```

Press **RACE** to run all five algorithms on the start board, **Shuffle** for a
new solvable board (made by random moves from the goal, so it always has a
solution), and **Reset** to go back to the original start. The speed slider
controls the animation (right = slower).

## التشغيل

مش محتاجة تثبّتي حاجة، Tkinter بييجي مع بايثون. افتحي التيرمينال جوه فولدر
المشروع واكتبي `py -3.12 gui.py` وبعدين دوسي **RACE**.

## Default start board results

Start: `1 2 _ / 4 8 3 / 7 6 5` → Goal: `1 2 3 / 4 5 6 / 7 8 _`

| Algorithm | Moves | Nodes expanded |
|---|---:|---:|
| BFS | 6 | 57 |
| DFS | 294 | 301 |
| UCS | 6 | 57 |
| Greedy | 6 | 7 |
| A\* | 6 | 7 |

The informed algorithms (Greedy and A\*) reach the goal after expanding only
7 nodes because the Manhattan heuristic guides them straight there, while DFS
wanders through 294 moves. BFS and UCS match here because every move costs 1,
so cheapest-first and level-by-level expand boards in the same order.
