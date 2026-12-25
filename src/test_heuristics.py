
from minimax import get_best_move

board = [[0 for _ in range(7)] for _ in range(6)]

heuristics = ["H1", "H2", "H3", "H4"]

for h in heuristics:

    move = get_best_move(
        board,
        depth=4,
        heuristic=h
    )

    print(h, "selected column:", move)
