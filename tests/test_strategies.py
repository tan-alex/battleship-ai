import pytest

from battleship.board import HIT, MISS, SUNK, Board
from battleship.game import run_game
from battleship.strategies import ParityHunt, Probability, RandomHunt

STRATEGIES = [RandomHunt, ParityHunt, Probability]


@pytest.mark.parametrize("cls", STRATEGIES)
def test_finishes_a_game(cls):
    board = Board.random(seed=5)
    shots = run_game(cls(seed=5), board)  # fire() raises on repeats
    assert board.done()
    assert 17 <= shots <= 100


@pytest.mark.parametrize("cls", STRATEGIES)
def test_targets_neighbors_after_hit(cls):
    strategy = cls(seed=0)
    strategy.update((4, 4), HIT)
    assert strategy.next_shot() in [(3, 4), (5, 4), (4, 3), (4, 5)]


@pytest.mark.parametrize("cls", STRATEGIES)
def test_forgets_sunk_ship(cls):
    strategy = cls(seed=0)
    strategy.update((0, 0), HIT)
    strategy.update((0, 1), SUNK, sunk=[(0, 0), (0, 1)])
    assert not strategy.hits
    assert strategy.left == [5, 4, 3, 3]


def test_parity_hunts_on_checkerboard():
    strategy = ParityHunt(seed=0)
    for _ in range(20):
        r, c = strategy.next_shot()
        assert (r + c) % 2 == 0
        strategy.update((r, c), MISS)


def test_probability_starts_near_middle():
    r, c = Probability(seed=0).next_shot()
    assert 3 <= r <= 6 and 3 <= c <= 6


def test_probability_follows_the_line():
    strategy = Probability(seed=0)
    strategy.update((4, 4), HIT)
    strategy.update((4, 5), HIT)
    assert strategy.next_shot() in [(4, 3), (4, 6)]


def test_ranking_over_many_games():
    def average(cls):
        shots = [run_game(cls(seed=i), Board.random(seed=1000 + i)) for i in range(30)]
        return sum(shots) / len(shots)

    assert average(Probability) < average(ParityHunt) < average(RandomHunt)
