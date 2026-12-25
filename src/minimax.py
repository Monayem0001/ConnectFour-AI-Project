
import math
import random

from heuristics import get_heuristic_score

ROWS = 6
COLS = 7

EMPTY = 0
AI = 2
HUMAN = 1


def get_valid_moves(board):
    moves = []

    for col in range(COLS):
        if board[0][col] == EMPTY:
            moves.append(col)

    return moves


def get_next_open_row(board, col):
    for row in range(ROWS - 1, -1, -1):
        if board[row][col] == EMPTY:
            return row

    return None


def drop_piece(board, row, col, piece):
    board[row][col] = piece


def winning_move(board, piece):
    for row in range(ROWS):
        for col in range(COLS - 3):
            if all(board[row][col + i] == piece for i in range(4)):
                return True

    for row in range(ROWS - 3):
        for col in range(COLS):
            if all(board[row + i][col] == piece for i in range(4)):
                return True

    for row in range(ROWS - 3):
        for col in range(COLS - 3):
            if all(board[row + i][col + i] == piece for i in range(4)):
                return True

    for row in range(3, ROWS):
        for col in range(COLS - 3):
            if all(board[row - i][col + i] == piece for i in range(4)):
                return True

    return False


def is_terminal(board):
    return (
        winning_move(board, AI)
        or winning_move(board, HUMAN)
        or len(get_valid_moves(board)) == 0
    )


def minimax(board, depth, alpha, beta, maximizing, heuristic):

    valid_moves = get_valid_moves(board)
    terminal = is_terminal(board)

    if depth == 0 or terminal:

        if terminal:
            if winning_move(board, AI):
                return None, 1000000 + depth

            elif winning_move(board, HUMAN):
                return None, -1000000 - depth

            else:
                return None, 0

        return None, get_heuristic_score(board, AI, heuristic)

    if maximizing:

        value = -math.inf
        best_col = random.choice(valid_moves)

        for col in valid_moves:

            row = get_next_open_row(board, col)
            temp_board = [r[:] for r in board]

            drop_piece(temp_board, row, col, AI)

            new_score = minimax(
                temp_board,
                depth - 1,
                alpha,
                beta,
                False,
                heuristic
            )[1]

            if new_score > value:
                value = new_score
                best_col = col

            alpha = max(alpha, value)

            if alpha >= beta:
                break

        return best_col, value

    else:

        value = math.inf
        best_col = random.choice(valid_moves)

        for col in valid_moves:

            row = get_next_open_row(board, col)
            temp_board = [r[:] for r in board]

            drop_piece(temp_board, row, col, HUMAN)

            new_score = minimax(
                temp_board,
                depth - 1,
                alpha,
                beta,
                True,
                heuristic
            )[1]

            if new_score < value:
                value = new_score
                best_col = col

            beta = min(beta, value)

            if alpha >= beta:
                break

        return best_col, value


def minimax_for_player(board, depth, alpha, beta, current_player, root_player, heuristic):

    valid_moves = get_valid_moves(board)
    terminal = is_terminal(board)

    opponent = HUMAN if root_player == AI else AI

    if depth == 0 or terminal:

        if terminal:
            if winning_move(board, root_player):
                return None, 1000000 + depth

            elif winning_move(board, opponent):
                return None, -1000000 - depth

            else:
                return None, 0

        return None, get_heuristic_score(board, root_player, heuristic)

    maximizing = current_player == root_player

    if maximizing:
        value = -math.inf
    else:
        value = math.inf

    best_col = random.choice(valid_moves)

    for col in valid_moves:

        row = get_next_open_row(board, col)
        temp_board = [r[:] for r in board]

        drop_piece(temp_board, row, col, current_player)

        next_player = HUMAN if current_player == AI else AI

        new_score = minimax_for_player(
            temp_board,
            depth - 1,
            alpha,
            beta,
            next_player,
            root_player,
            heuristic
        )[1]

        if maximizing:
            if new_score > value:
                value = new_score
                best_col = col

            alpha = max(alpha, value)

        else:
            if new_score < value:
                value = new_score
                best_col = col

            beta = min(beta, value)

        if alpha >= beta:
            break

    return best_col, value


def get_best_move_for_player(board, player, depth=4, heuristic="H4"):

    valid_moves = get_valid_moves(board)

    if not valid_moves:
        return None

    col, score = minimax_for_player(
        board,
        depth,
        -math.inf,
        math.inf,
        player,
        player,
        heuristic
    )

    return col

def get_best_move(board, depth=4, heuristic="H4"):

    valid_moves = get_valid_moves(board)

    if not valid_moves:
        return None

    col, score = minimax(
        board,
        depth,
        -math.inf,
        math.inf,
        True,
        heuristic
    )

    return col
