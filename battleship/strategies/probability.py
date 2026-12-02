"""Count every placement of the remaining ships that fits the shots so far; fire at the busiest cell."""

import numpy as np

from battleship.strategies.base import Strategy, placements


class Probability(Strategy):
    def next_shot(self):
        counts = self.density()
        counts[self.tried] = -1
        return self.pick(np.argwhere(counts == counts.max()))

    def density(self):
        blocked = self.tried.copy()  # misses and sunk ships
        for cell in self.hits:
            blocked[cell] = False

        counts = np.zeros((self.size, self.size))
        for length in self.left:
            for cells in placements(self.size, length):
                if any(blocked[cell] for cell in cells):
                    continue
                hits = sum(cell in self.hits for cell in cells)
                if self.hits and not hits:
                    continue  # while a ship is wounded, only count placements through it
                for cell in cells:
                    counts[cell] += 1 + hits
        return counts
