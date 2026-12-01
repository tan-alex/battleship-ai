from battleship.board import Board
from battleship.game import run_game
from battleship.strategies.base import Strategy


class Sweep(Strategy):
    """Fires left to right, top to bottom."""

    def __init__(self, size=10):
        super().__init__(size)
        self.cells = [(r, c) for r in range(size) for c in range(size)]

    def next_shot(self):
        return self.cells.pop(0)


def test_run_game_counts_shots():
    board = Board(5)
    board.place(2, 0, 0, horizontal=True)
    board.place(3, 2, 1, horizontal=False)
    assert run_game(Sweep(5), board) == 22  # last ship cell is (4, 1)


def test_run_game_on_random_board():
    board = Board.random(seed=3)
    shots = run_game(Sweep(), board)
    assert board.done()
    assert 17 <= shots <= 100
