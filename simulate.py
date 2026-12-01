"""Run N games per strategy and save shot counts to results/."""

import argparse
import os
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")  # numpy threads slow the small matrix products down a lot
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from functools import partial
from pathlib import Path

import pandas as pd

from battleship.board import Board
from battleship.game import run_game
from battleship.human import fit_prior, heatmap, human_board
from battleship.strategies import MonteCarlo, ParityHunt, Probability, RandomHunt

HUMAN = fit_prior(heatmap())

STRATEGIES = {
    "random_hunt": RandomHunt,
    "parity_hunt": ParityHunt,
    "probability": Probability,
    "monte_carlo": MonteCarlo,
    "monte_carlo_human": partial(MonteCarlo, prior=HUMAN),
}

BOARDS = {
    "random": Board.random,
    "human": partial(human_board, HUMAN),
}


def simulate(n, seed=0, strategies=STRATEGIES, boards=BOARDS):
    # every strategy plays the same n boards of each kind
    rows = []
    for kind, make_board in boards.items():
        for name, make in strategies.items():
            start = time.time()
            for game in range(n):
                board = make_board(seed=seed + game)
                shots = run_game(make(seed=seed + game), board)
                rows.append({"boards": kind, "strategy": name, "game": game, "shots": shots})
            print(f"{kind} boards, {name}: {n} games in {time.time() - start:.1f}s")
    return pd.DataFrame(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-n", type=int, default=1000, help="games per strategy and board kind")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--out", default="results/shots.csv")
    args = parser.parse_args()

    df = simulate(args.n, args.seed)
    Path(args.out).parent.mkdir(exist_ok=True)
    df.to_csv(args.out, index=False)
    print(df.groupby(["boards", "strategy"])["shots"].describe().round(1))


if __name__ == "__main__":
    main()
