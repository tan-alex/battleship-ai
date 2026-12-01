from simulate import simulate


def test_simulate():
    df = simulate(3, seed=1)
    assert len(df) == 9
    assert set(df.columns) == {"strategy", "game", "shots"}
    assert df["shots"].between(17, 100).all()


def test_simulate_is_reproducible():
    assert simulate(2, seed=4).equals(simulate(2, seed=4))
