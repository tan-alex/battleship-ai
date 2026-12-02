"""Where people put their ships, from cliambrown/battleship-data, as a prior and as boards."""

from pathlib import Path

import numpy as np
import pandas as pd

from battleship.board import SHIPS, Board
from battleship.strategies.base import masks, placements

DATA = Path(__file__).parent.parent / "data" / "human" / "battleship_game_squares.csv"


def heatmap(path=DATA):
    # chance that a person puts a ship on each square
    df = pd.read_csv(path)
    counts = df[df.ai_ships == 0].groupby("square")["games"].sum().sort_index()
    games = counts.sum() / sum(SHIPS)
    return (counts.to_numpy() / games).reshape(10, 10)


def fit_prior(heat, ships=SHIPS, steps=100):
    # reweigh placements until the fleet covers each square as often as people do
    size = len(heat)
    m = {n: masks(size, n).astype(float) for n in set(ships)}
    prior = {n: np.ones(len(m[n])) for n in m}
    target = np.log(heat.ravel())
    for _ in range(steps):
        cover = sum(prior[n] @ m[n] / prior[n].sum() for n in ships)
        step = target - np.log(cover)
        for n in prior:
            prior[n] *= np.exp(m[n] @ step / n)
    return prior


def human_board(prior, size=10, ships=SHIPS, seed=None):
    # draw each ship from the prior; start over if any two overlap
    rng = np.random.default_rng(seed)
    options = {n: placements(size, n) for n in set(ships)}
    while True:
        board = Board(size)
        for n in ships:
            p = prior[n] / prior[n].sum()
            cells = options[n][rng.choice(len(p), p=p)]
            (r, c), (r2, _) = cells[0], cells[1]
            if not board.place(n, r, c, horizontal=r == r2):
                break
        else:
            return board
