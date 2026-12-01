"""run_game(strategy, board) -> number of shots to sink every ship."""


def run_game(strategy, board):
    shots = 0
    while not board.done():
        shot = strategy.next_shot()
        result = board.fire(*shot)
        strategy.update(shot, result)
        shots += 1
    return shots
