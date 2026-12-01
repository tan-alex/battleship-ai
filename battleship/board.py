"""Board: hidden ship layout; answers fire(r, c) with MISS / HIT / SUNK."""

import numpy as np

MISS, HIT, SUNK = "miss", "hit", "sunk"
SHIPS = (5, 4, 3, 3, 2)


class Board:
    def __init__(self, size=10):
        self.size = size
        self.grid = np.zeros((size, size), dtype=int)  # 0 is water, k is ship k
        self.shots = np.zeros((size, size), dtype=bool)
        self.left = {}  # ship id -> cells not yet hit

    @classmethod
    def random(cls, size=10, ships=SHIPS, seed=None):
        rng = np.random.default_rng(seed)
        board = cls(size)
        for length in ships:
            placed = False
            while not placed:
                r, c = rng.integers(size, size=2)
                placed = board.place(length, r, c, rng.random() < 0.5)
        return board

    def place(self, length, r, c, horizontal):
        dr, dc = (0, 1) if horizontal else (1, 0)
        cells = [(r + i * dr, c + i * dc) for i in range(length)]
        if not all(self.on_board(*cell) and self.grid[cell] == 0 for cell in cells):
            return False

        ship = len(self.left) + 1
        for cell in cells:
            self.grid[cell] = ship
        self.left[ship] = length
        return True

    def fire(self, r, c):
        if not self.on_board(r, c) or self.shots[r, c]:
            raise ValueError(f"can't fire at {(r, c)}")

        self.shots[r, c] = True
        ship = self.grid[r, c]
        if ship == 0:
            return MISS
        self.left[ship] -= 1
        return SUNK if self.left[ship] == 0 else HIT

    def ship_cells(self, r, c):
        return [(int(i), int(j)) for i, j in np.argwhere(self.grid == self.grid[r, c])]

    def done(self):
        return all(n == 0 for n in self.left.values())

    def on_board(self, r, c):
        return 0 <= r < self.size and 0 <= c < self.size

    def __str__(self):
        rows = []
        for r in range(self.size):
            row = ""
            for c in range(self.size):
                if self.shots[r, c]:
                    row += "X" if self.grid[r, c] else "o"
                else:
                    row += "#" if self.grid[r, c] else "."
            rows.append(" ".join(row))
        return "\n".join(rows)
