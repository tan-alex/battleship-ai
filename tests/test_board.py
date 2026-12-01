import numpy as np
import pytest

from battleship.board import HIT, MISS, SHIPS, SUNK, Board


def test_place_horizontal_and_vertical():
    board = Board(5)
    assert board.place(3, 0, 0, horizontal=True)
    assert board.place(2, 1, 4, horizontal=False)
    assert list(board.grid[0, :3]) == [1, 1, 1]
    assert list(board.grid[1:3, 4]) == [2, 2]


def test_place_rejects_overlap_and_edges():
    board = Board(5)
    assert board.place(3, 0, 0, horizontal=True)
    assert not board.place(2, 0, 2, horizontal=False)  # overlaps
    assert not board.place(3, 0, 3, horizontal=True)  # runs off the right
    assert not board.place(3, 3, 0, horizontal=False)  # runs off the bottom
    assert board.grid.sum() == 3


def test_fire_miss_hit_sunk():
    board = Board(5)
    board.place(2, 0, 0, horizontal=True)
    assert board.fire(4, 4) == MISS
    assert board.fire(0, 0) == HIT
    assert not board.done()
    assert board.fire(0, 1) == SUNK
    assert board.done()


def test_sunk_is_per_ship():
    board = Board(5)
    board.place(2, 0, 0, horizontal=True)
    board.place(2, 1, 0, horizontal=True)
    assert board.fire(0, 0) == HIT
    assert board.fire(1, 0) == HIT
    assert board.fire(0, 1) == SUNK
    assert not board.done()
    assert board.fire(1, 1) == SUNK
    assert board.done()


def test_fire_twice_or_off_board_raises():
    board = Board(5)
    board.fire(2, 2)
    with pytest.raises(ValueError):
        board.fire(2, 2)
    with pytest.raises(ValueError):
        board.fire(5, 0)


def test_random_board():
    board = Board.random(seed=1)
    assert len(board.left) == len(SHIPS)
    assert np.count_nonzero(board.grid) == sum(SHIPS)
    for ship, length in enumerate(SHIPS, start=1):
        assert np.count_nonzero(board.grid == ship) == length


def test_random_board_is_seeded():
    a = Board.random(seed=7)
    b = Board.random(seed=7)
    assert (a.grid == b.grid).all()


def test_ship_cells():
    board = Board(5)
    board.place(3, 1, 1, horizontal=False)
    assert board.ship_cells(2, 1) == [(1, 1), (2, 1), (3, 1)]
