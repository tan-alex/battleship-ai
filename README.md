# Battleship AI

How many shots does it take to sink every ship? This project compares three strategies over many simulated games:

1. **Random + hunt**: fire at random; after a hit, try the neighbors.
2. **Parity + hunt**: fire only on a checkerboard pattern; after a hit, try the neighbors.
3. **Probability density**: count every ship placement consistent with the hits and misses so far, and fire at the most likely cell.

## Setup

```bash
uv sync          # creates .venv with Python 3.12 and all dependencies
uv run pytest    # run tests
```

## Layout

```
battleship/          game logic and strategies
simulate.py          run N games per strategy, save results
notebooks/           analysis and plots
tests/               unit tests
```
