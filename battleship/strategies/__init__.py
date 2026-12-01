"""AI strategies. Each implements next_shot() and update(shot, result, sunk)."""

from battleship.strategies.monte_carlo import MonteCarlo
from battleship.strategies.parity_hunt import ParityHunt
from battleship.strategies.probability import Probability
from battleship.strategies.random_hunt import RandomHunt
