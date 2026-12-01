"""Sample whole fleets that fit every shot so far; fire where ships turn up most often."""

import numpy as np

from battleship.board import SHIPS
from battleship.strategies.base import Strategy, masks


class MonteCarlo(Strategy):
    def __init__(self, size=10, ships=SHIPS, seed=None, prior=None, draws=5000):
        super().__init__(size, ships, seed)
        self.draws = draws
        self.masks = {n: masks(size, n) for n in set(ships)}
        # prior[n] weighs each placement of a length n ship; uniform by default
        self.prior = prior or {n: np.ones(len(m)) for n, m in self.masks.items()}

    def next_shot(self):
        heat = self.posterior()
        heat[self.tried] = -1
        return self.pick(np.argwhere(heat == heat.max()))

    def posterior(self):
        tried = self.tried.ravel()
        hits = np.zeros(tried.shape, dtype=bool)
        for r, c in self.hits:
            hits[r * self.size + c] = True
        blocked = tried & ~hits

        fleets = np.zeros((self.draws, len(tried)), dtype=int)
        weights = np.ones(self.draws)
        for n in self.left:
            m, prior = self.masks[n], self.prior[n]
            # a ship can't touch a miss or a sunk ship, and can't be all hits (it would have sunk)
            ok = ~(m & blocked).any(1) & ~(m <= tried).all(1)
            # draw ships near the hits more often, then undo that bias with importance weights
            q = prior * ok * (1 + 20 * (m & hits).sum(1))
            q /= q.sum()
            picks = self.rng.choice(len(q), size=self.draws, p=q)
            fleets += m[picks]
            weights *= prior[picks] / q[picks]

        # keep fleets with no overlaps that explain every hit
        valid = (fleets.max(1) <= 1) & (fleets[:, hits] > 0).all(1)
        weights *= valid
        if not weights.any():
            weights = valid + 1e-9  # nothing fit, so fall back on the raw draws
        return (weights @ fleets).reshape(self.size, self.size)
