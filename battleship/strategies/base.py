"""Base class for strategies: next_shot() picks a cell, update() takes the result."""

import numpy as np

from battleship.board import SHIPS


class Strategy:
    def __init__(self, size=10, ships=SHIPS, seed=None):
        self.size = size
        self.ships = ships
        self.rng = np.random.default_rng(seed)

    def next_shot(self):
        raise NotImplementedError

    def update(self, shot, result):
        pass
