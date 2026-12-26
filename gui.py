# gui.py - The race window: five cards, animation, and comparison charts.
# Run this file only:  py -3.12 gui.py
import math
import random
import tkinter as tk

from problem import START, GOAL, neighbors, run_algorithm
from bfs import bfs
from dfs import dfs
from ucs import ucs
from greedy import greedy
from astar import astar

ALGORITHMS = [("Uninformed", "BFS (Breadth-First)", bfs),
              ("Uninformed", "DFS (Depth-First)", dfs),
              ("Uninformed", "UCS (Uniform Cost)", ucs),
              ("Informed", "Greedy (Best-First)", greedy),
              ("Informed", "A* (A-Star)", astar)]

BG, CARD, SLOT, TEXT, MUTED, GOLD = "#0b1220", "#16213a", "#0f172a", "#e2e8f0", "#8aa0c0", "#facc15"
COLORS, CARD_W, BOARD = {"Uninformed": "#f59e0b", "Informed": "#22d3ee"}, 215, 180
short = lambda n: n.split(" (")[0]
def mk(cls, p, pack=None, **kw):
    w = cls(p, **kw); w.pack(**(pack or {})); return w
def lbl(p, text="", bg=CARD, fg=TEXT, size=10, bold=False, font="Arial", pack=None, **kw):
    return mk(tk.Label, p, pack, text=text, bg=bg, fg=fg, font=(font, size, "bold" if bold else "normal"), **kw)
cv = lambda p, w, h, bg, **pk: mk(tk.Canvas, p, pk, width=w, height=h, bg=bg, highlightthickness=0)
def draw_board(canvas, state, size, color):
    canvas.delete("all")
    gap = size * 0.04; t = (size - 4 * gap) / 3; r = t * 0.2
    for i, v in enumerate(state):
        x, y = gap + i % 3 * (t + gap), gap + i // 3 * (t + gap)
        x2, y2 = x + t, y + t
        canvas.create_polygon([x+r, y, x2-r, y, x2, y, x2, y+r, x2, y2-r, x2, y2, x2-r, y2, x+r, y2, x, y2, x, y2-r, x, y+r, x, y],
                              smooth=True, fill=color if v else SLOT, outline="")
        if v: canvas.create_text(x + t / 2, y + t / 2, text=str(v), fill=BG, font=("Arial", max(8, int(t * 0.45)), "bold"))
class Card:
    def __init__(self, parent, typ, name, func):
        self.name, self.func, self.color, self.path, self.idx, self.stride = name, func, COLORS[typ], None, 0, 1
        f = mk(tk.Frame, parent, dict(side="left", padx=6), bg=CARD, width=CARD_W, padx=10, pady=10)
        lbl(f, short(name), size=16, bold=True)
        lbl(f, "INFORMED" if typ == "Informed" else "BLIND / UNINFORMED", bg=self.color, fg=BG, size=8, bold=True, padx=6, pady=1, pack=dict(pady=(2, 8)))
        self.canvas, self.bar = cv(f, BOARD, BOARD, CARD), cv(f, BOARD, 6, SLOT, pady=(8, 4))
        self.status = lbl(f, "Ready", fg=MUTED)
        self.stats = lbl(f, font="Consolas", justify="left", anchor="w", width=24, height=6, pack=dict(pady=(4, 0)))
    def reset(self, state):
        self.path, self.idx = None, 0
        draw_board(self.canvas, state, BOARD, self.color); self.bar.delete("all")
        self.status.config(text="Ready", fg=MUTED); self.stats.config(text="")
    def show_result(self, res, medals):
        if not res["path"]: return self.status.config(text="No solution", fg="#f87171")
        self.path, self.idx, self.stride = res["path"], 0, max(1, len(res["path"]) // 120)
        self.status.config(text="Solving...", fg=self.color)
        lines = [f"Time  : {res['time'] * 1000:.1f} ms", f"Nodes : {res['nodes']}", f"Moves : {res['moves']}"] + ["★ " + m for m in medals]
        self.stats.config(text="\n".join(lines), fg=GOLD if medals else TEXT)
    def tick(self):
        """بيحرك خطوة. بيرجع True لو لسه شغال."""
        if not self.path or self.idx >= len(self.path) - 1: return False
        last = len(self.path) - 1; self.idx = min(last, self.idx + self.stride)
        draw_board(self.canvas, self.path[self.idx], BOARD, self.color); self.bar.delete("all")
        self.bar.create_rectangle(0, 0, BOARD * self.idx / last, 6, fill=self.color, outline="")
        if self.idx == last: self.status.config(text="Solved ✔" + (f"  (fast-forward x{self.stride})" if self.stride > 1 else ""), fg="#4ade80")
        return self.idx < last
class RaceApp:
    def __init__(self, root):
        self.root, self.start, self.busy = root, START, False
        root.title("8-Puzzle  |  Search Algorithms Race"); root.configure(bg=BG); root.resizable(False, False)
        lbl(root, "8-PUZZLE  ·  SEARCH ALGORITHMS RACE", bg=BG, size=20, bold=True, pack=dict(pady=(14, 0)))
        legend = mk(tk.Frame, root, dict(pady=(2, 8)), bg=BG)
        for t, c in (("■ Blind / Uninformed (BFS, DFS, UCS)", COLORS["Uninformed"]), ("■ Informed (Greedy, A*)", COLORS["Informed"])):
            lbl(legend, t, bg=BG, fg=c, bold=True, pack=dict(side="left", padx=10))
        bar = mk(tk.Frame, root, dict(pady=4), bg=BG)
        self.preview = cv(bar, 90, 90, BG, side="left", padx=(0, 6))
        lbl(bar, "Start\nstate", bg=BG, fg=MUTED, size=9, pack=dict(side="left", padx=(0, 18)))
        self.btns = [mk(tk.Button, bar, dict(side="left", padx=4), text=t, command=cmd, bg=col, fg="white", activebackground=col, activeforeground="white",
                        font=("Arial", 11, "bold"), relief="flat", padx=16, pady=6, cursor="hand2")
                     for t, col, cmd in (("▶  RACE", "#22c55e", self.race), ("Shuffle", "#6366f1", self.shuffle), ("Reset", "#64748b", self.reset))]
        lbl(bar, "Speed", bg=BG, fg=MUTED, pack=dict(side="left", padx=(20, 4)))
        self.speed = mk(tk.Scale, bar, dict(side="left"), from_=15, to=500, orient="horizontal", length=140, showvalue=False, bg=BG, fg=TEXT, troughcolor=CARD, highlightthickness=0); self.speed.set(120)
        lbl(bar, "(right = slower)", bg=BG, fg=MUTED, size=8, pack=dict(side="left", padx=4))
        row = mk(tk.Frame, root, dict(padx=10, pady=8), bg=BG); self.cards = [Card(row, typ, name, func) for typ, name, func in ALGORITHMS]
        self.chart = cv(root, CARD_W * 5 + 60, 170, BG, padx=10, pady=(0, 12))
        self.reset()
    def set_busy(self, v):
        self.busy = v
        for b in self.btns: b.config(state="disabled" if v else "normal")
    def refresh(self):
        draw_board(self.preview, self.start, 90, "#94a3b8")
        for c in self.cards: c.reset(self.start)
        self.chart.delete("all"); self.chart.create_text(10, 80, anchor="w", fill=MUTED, font=("Arial", 12), text="Press RACE to compare the five algorithms")
    def reset(self):
        if not self.busy: self.start = START; self.refresh()
    def shuffle(self):
        if self.busy: return
        s, prev = GOAL, None
        for _ in range(random.randint(25, 45)): prev, s = s, random.choice([n for n in neighbors(s) if n != prev])
        self.start = s; self.refresh()
    def race(self):
        if self.busy: return
        if self.start == GOAL: self.shuffle()
        self.set_busy(True); self.refresh()
        results = []
        try:
            for c in self.cards:
                c.status.config(text="Searching...", fg=c.color); self.root.update()
                results.append(run_algorithm(c.func, self.start)); c.status.config(text="Done", fg=c.color)
        except tk.TclError: return          # اتقفلت النافذة وسط البحث
        ok, keys = [r for r in results if r["path"]], (("fastest", "time"), ("fewest nodes", "nodes"), ("shortest", "moves"))
        best = {n: min((r[k] for r in ok), default=None) for n, k in keys}
        for c, r in zip(self.cards, results): c.show_result(r, [n for n, k in keys if r["path"] and r[k] == best[n]])
        self.draw_chart(results); self.animate()
    def animate(self):
        if any([c.tick() for c in self.cards]): self.root.after(self.speed.get(), self.animate)   # list عشان كل الكروت تتحرك مع بعض
        else: self.set_busy(False)
    def draw_chart(self, results):
        ch, pw = self.chart, (CARD_W * 5 + 60) / 3; ch.delete("all")
        for p, (title, get, fmt) in enumerate((("Nodes expanded", lambda r: r["nodes"], "{:.0f}"), ("Path length (moves)", lambda r: r["moves"], "{:.0f}"),
                                               ("Time (ms)", lambda r: r["time"] * 1000, "{:.1f}"))):
            x0, vals = p * pw + 8, [get(r) if r["path"] else 0 for r in results]
            ch.create_text(x0, 8, anchor="w", fill=TEXT, font=("Arial", 10, "bold"), text=f"{title}  (log scale)")
            top = max(math.log10(1 + v) for v in vals) or 1
            for i, (card, v) in enumerate(zip(self.cards, vals)):
                y, bw = 30 + i * 27, (pw - 150) * math.log10(1 + v) / top
                ch.create_text(x0, y + 8, anchor="w", fill=MUTED, font=("Arial", 9), text=short(card.name))
                ch.create_rectangle(x0 + 55, y, x0 + 55 + max(bw, 2), y + 16, fill=card.color, outline="")
                ch.create_text(x0 + 60 + bw, y + 8, anchor="w", fill=TEXT, font=("Consolas", 9), text=fmt.format(v))
if __name__ == "__main__":
    root = tk.Tk(); RaceApp(root); root.mainloop()
