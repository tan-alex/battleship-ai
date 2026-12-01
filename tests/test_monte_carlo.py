import numpy as np

from battleship.board import HIT, MISS, SUNK, Board
from battleship.game import run_game
from battleship.human import fit_prior, heatmap, human_board
from battleship.strategies import MonteCarlo


def test_finishes_a_game():
    board = Board.random(seed=2)
    run_game(MonteCarlo(seed=2, draws=500), board)
    assert board.done()


def test_targets_neighbors_after_hit():
    strategy = MonteCarlo(seed=0, draws=500)
    strategy.update((4, 4), HIT)
    assert strategy.next_shot() in [(3, 4), (5, 4), (4, 3), (4, 5)]


def test_posterior_respects_shots():
    strategy = MonteCarlo(seed=0, draws=500)
    strategy.update((0, 0), MISS)
    strategy.update((5, 5), HIT)
    strategy.update((5, 6), SUNK, sunk=[(5, 5), (5, 6)])
    heat = strategy.posterior()
    assert heat[0, 0] == 0
    assert heat[5, 5] == 0 and heat[5, 6] == 0


def test_only_ship_left_is_found():
    # one 2-long ship, every square but a 1x2 gap ruled out
    strategy = MonteCarlo(size=4, ships=[2], seed=0, draws=200)
    for r in range(4):
        for c in range(4):
            if (r, c) not in [(2, 1), (2, 2)]:
                strategy.update((r, c), MISS)
    assert strategy.next_shot() in [(2, 1), (2, 2)]


def test_human_heatmap():
    heat = heatmap()
    assert heat.shape == (10, 10)
    assert np.isclose(heat.sum(), 17)


def test_prior_matches_heatmap():
    heat = heatmap()
    prior = fit_prior(heat)
    strategy = MonteCarlo(seed=0, prior=prior, draws=20000)
    heat_mc = strategy.posterior()
    assert np.abs(heat_mc / heat_mc.sum() * 17 - heat).max() < 0.03


def test_human_board():
    board = human_board(fit_prior(heatmap()), seed=1)
    assert np.count_nonzero(board.grid) == 17
    assert (human_board(fit_prior(heatmap()), seed=1).grid == board.grid).all()
