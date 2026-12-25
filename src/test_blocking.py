from minimax import get_best_move

board = [
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0],
    [1, 1, 1, 0, 2, 0, 0]
]

for h in ["H1", "H2", "H3", "H4"]:

    move = get_best_move(
        board,
        depth=4,
        heuristic=h
    )

    print(h, "selected column:", move)
    