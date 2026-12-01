from functools import partial

from battleship.strategies import MonteCarlo, RandomHunt
from simulate import simulate

FAST = {"random_hunt": RandomHunt, "monte_carlo": partial(MonteCarlo, draws=200)}


def test_simulate():
    df = simulate(3, seed=1, strategies=FAST)
    assert len(df) == 3 * 2 * 2
    assert set(df.columns) == {"boards", "strategy", "game", "shots"}
    assert df["shots"].between(17, 100).all()


def test_simulate_is_reproducible():
    assert simulate(2, seed=4, strategies=FAST).equals(simulate(2, seed=4, strategies=FAST))
