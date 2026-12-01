# Battleship AI

How many shots does it take to sink every ship? This project compares four strategies over many simulated games:

1. **Random + hunt**: fire at random; after a hit, try the neighbors.
2. **Parity + hunt**: fire only on a checkerboard pattern; after a hit, try the neighbors.
3. **Probability density**: count every ship placement consistent with the hits and misses so far, and fire at the most likely cell.
4. **Monte Carlo posterior**: sample whole fleets (no overlaps, every hit explained) from a prior over placements, and fire at the square most often occupied. With a uniform prior this is the exact version of 3; with a prior fitted to human games it also learns where people like to hide ships.

Each strategy plays boards placed at random and "human" boards. The data only has how often people covered each square, not whole boards, so human boards are drawn from placement weights fitted to match those per-square rates.

## Setup

```bash
uv sync                      # creates .venv with Python 3.12 and all dependencies
uv run pytest                # run tests
uv run python simulate.py    # 1000 games per strategy and board kind -> results/shots.csv
```

## Layout

```
battleship/          game logic, strategies and the human placement prior
data/human/          human ship placements (see Credits)
simulate.py          run N games per strategy, save results
notebooks/           analysis and plots
tests/               unit tests
```

## Credits

The idea for this project, and the probability approach, come from C. Liam Brown's [Battleship methodology](https://cliambrown.com/battleship/methodology.php).

The human placement data in `data/human/` is from [cliambrown/battleship-data](https://github.com/cliambrown/battleship-data) (MIT license, copied in `data/human/LICENSE`): ship placements from about 60,000 games people played against his online AI.
