"""Like random hunt, but only hunts on a checkerboard, since every ship covers one of its squares."""

import numpy as np

from battleship.strategies.random_hunt import RandomHunt


class ParityHunt(RandomHunt):
    def hunt(self):
        cells = [cell for cell in np.argwhere(~self.tried) if sum(cell) % 2 == 0]
        if not cells:
            cells = np.argwhere(~self.tried)
        return self.pick(cells)
