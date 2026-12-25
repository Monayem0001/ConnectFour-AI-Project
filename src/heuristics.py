
ROWS = 6
COLS = 7

EMPTY = 0
AI = 2
HUMAN = 1


def get_all_windows(board):
    windows = []

    # Horizontal windows
    for row in range(ROWS):
        for col in range(COLS - 3):
            windows.append([
                board[row][col + i] for i in range(4)
            ])

    # Vertical windows
    for row in range(ROWS - 3):
        for col in range(COLS):
            windows.append([
                board[row + i][col] for i in range(4)
            ])

    # Positive diagonal windows
    for row in range(ROWS - 3):
        for col in range(COLS - 3):
            windows.append([
                board[row + i][col + i] for i in range(4)
            ])

    # Negative diagonal windows
    for row in range(3, ROWS):
        for col in range(COLS - 3):
            windows.append([
                board[row - i][col + i] for i in range(4)
            ])

    return windows


def evaluate_patterns(board, piece):
    opponent = HUMAN if piece == AI else AI
    score = 0

    for window in get_all_windows(board):
        own = window.count(piece)
        enemy = window.count(opponent)
        empty = window.count(EMPTY)

        if enemy == 0:
            if own == 4:
                score += 100
            elif own == 3 and empty == 1:
                score += 10
            elif own == 2 and empty == 2:
                score += 3

        if own == 0:
            if enemy == 3 and empty == 1:
                score -= 10
            elif enemy == 2 and empty == 2:
                score -= 3

    return score


# H1: Center Control Heuristic
def heuristic_1(board, piece):
    center_col = COLS // 2
    score = 0

    for row in range(ROWS):
        if board[row][center_col] == piece:
            score += 10

    return score


# H2: Offensive Heuristic
def heuristic_2(board, piece):
    opponent = HUMAN if piece == AI else AI
    score = 0

    for window in get_all_windows(board):
        own = window.count(piece)
        enemy = window.count(opponent)
        empty = window.count(EMPTY)

        if enemy == 0:
            if own == 4:
                score += 100
            elif own == 3 and empty == 1:
                score += 20
            elif own == 2 and empty == 2:
                score += 5

    return score


# H3: Defensive Heuristic
def heuristic_3(board, piece):
    opponent = HUMAN if piece == AI else AI
    score = 0

    for window in get_all_windows(board):
        own = window.count(piece)
        enemy = window.count(opponent)
        empty = window.count(EMPTY)

        if own == 0:
            if enemy == 4:
                score -= 100
            elif enemy == 3 and empty == 1:
                score -= 30
            elif enemy == 2 and empty == 2:
                score -= 5

    return score


# H4: Balanced Heuristic
def heuristic_4(board, piece):
    center_score = heuristic_1(board, piece)
    offensive_score = heuristic_2(board, piece)
    defensive_score = heuristic_3(board, piece)

    return (
        3 * center_score
        + 2 * offensive_score
        + 3 * defensive_score
    )


def get_heuristic_score(board, piece, heuristic):
    if heuristic == "H1":
        return heuristic_1(board, piece)

    elif heuristic == "H2":
        return heuristic_2(board, piece)

    elif heuristic == "H3":
        return heuristic_3(board, piece)

    elif heuristic == "H4":
        return heuristic_4(board, piece)

    else:
        raise ValueError("Invalid heuristic name")
