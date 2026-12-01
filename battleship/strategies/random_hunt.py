"""Fire at random until a hit, then try the neighbors of each hit."""

import numpy as np

from battleship.board import HIT, SHIPS
from battleship.strategies.base import Strategy


class RandomHunt(Strategy):
    def __init__(self, size=10, ships=SHIPS, seed=None):
        super().__init__(size, ships, seed)
        self.targets = []

    def next_shot(self):
        while self.targets:
            r, c = self.targets.pop()
            if not self.tried[r, c]:
                return r, c
        return self.hunt()

    def hunt(self):
        return self.pick(np.argwhere(~self.tried))

    def update(self, shot, result, sunk=None):
        super().update(shot, result, sunk)
        if result == HIT:
            self.targets += self.neighbors(*shot)
        if not self.hits:
            self.targets = []
