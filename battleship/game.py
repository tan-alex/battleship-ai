"""run_game(strategy, board) -> number of shots to sink every ship."""

from battleship.board import SUNK


def run_game(strategy, board):
    shots = 0
    while not board.done():
        shot = strategy.next_shot()
        result = board.fire(*shot)
        sunk = board.ship_cells(*shot) if result == SUNK else None
        strategy.update(shot, result, sunk)
        shots += 1
    return shots
