"""Base class for strategies: next_shot() picks a cell, update() takes the result."""

import numpy as np

from battleship.board import HIT, SHIPS, SUNK


class Strategy:
    def __init__(self, size=10, ships=SHIPS, seed=None):
        self.size = size
        self.rng = np.random.default_rng(seed)
        self.tried = np.zeros((size, size), dtype=bool)
        self.hits = set()  # hits on ships that are still afloat
        self.left = list(ships)  # lengths of ships still afloat

    def next_shot(self):
        raise NotImplementedError

    def update(self, shot, result, sunk=None):
        self.tried[shot] = True
        if result == HIT:
            self.hits.add(shot)
        elif result == SUNK:
            self.hits -= set(sunk)
            self.left.remove(len(sunk))

    def neighbors(self, r, c):
        cells = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
        return [(i, j) for i, j in cells
                if 0 <= i < self.size and 0 <= j < self.size and not self.tried[i, j]]

    def pick(self, cells):
        r, c = cells[self.rng.integers(len(cells))]
        return int(r), int(c)
