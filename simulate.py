"""Run N games per strategy and save shot counts to results/."""

import argparse
import time
from pathlib import Path

import pandas as pd

from battleship.board import Board
from battleship.game import run_game
from battleship.strategies import ParityHunt, Probability, RandomHunt

STRATEGIES = {
    "random_hunt": RandomHunt,
    "parity_hunt": ParityHunt,
    "probability": Probability,
}


def simulate(n, seed=0):
    # every strategy plays the same n boards
    rows = []
    for name, cls in STRATEGIES.items():
        start = time.time()
        for game in range(n):
            board = Board.random(seed=seed + game)
            shots = run_game(cls(seed=seed + game), board)
            rows.append({"strategy": name, "game": game, "shots": shots})
        print(f"{name}: {n} games in {time.time() - start:.1f}s")
    return pd.DataFrame(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-n", type=int, default=1000, help="games per strategy")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--out", default="results/shots.csv")
    args = parser.parse_args()

    df = simulate(args.n, args.seed)
    Path(args.out).parent.mkdir(exist_ok=True)
    df.to_csv(args.out, index=False)
    print(df.groupby("strategy")["shots"].describe().round(1))


if __name__ == "__main__":
    main()
