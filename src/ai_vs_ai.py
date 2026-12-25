
import random
import csv

from minimax import (
    get_best_move,
    get_valid_moves,
    get_next_open_row,
    winning_move
)

ROWS = 6
COLS = 7

EMPTY = 0
RANDOM_AI = 1
SMART_AI = 2

GAMES_PER_HEURISTIC = 100
SEARCH_DEPTH = 4

HEURISTICS = ["H1", "H2", "H3", "H4"]


def create_board():
    return [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]


def play_game(heuristic, starting_player):

    board = create_board()
    current_player = starting_player

    while True:

        valid_moves = get_valid_moves(board)

        if not valid_moves:
            return "Draw"

        if current_player == RANDOM_AI:

            col = random.choice(valid_moves)

        else:

            col = get_best_move(
                board,
                depth=SEARCH_DEPTH,
                heuristic=heuristic
            )

        row = get_next_open_row(board, col)
        board[row][col] = current_player

        if winning_move(board, current_player):

            if current_player == SMART_AI:
                return "Smart AI"

            return "Random AI"

        current_player = 3 - current_player


def run_experiments():

    results = []

    for heuristic in HEURISTICS:

        smart_wins = 0
        random_wins = 0
        draws = 0

        print("\nTesting", heuristic)

        for game in range(GAMES_PER_HEURISTIC):

            if game % 2 == 0:
                starting_player = RANDOM_AI
            else:
                starting_player = SMART_AI

            result = play_game(
                heuristic,
                starting_player
            )

            if result == "Smart AI":
                smart_wins += 1

            elif result == "Random AI":
                random_wins += 1

            else:
                draws += 1

        win_rate = smart_wins / GAMES_PER_HEURISTIC * 100
        loss_rate = random_wins / GAMES_PER_HEURISTIC * 100
        draw_rate = draws / GAMES_PER_HEURISTIC * 100

        results.append([
            heuristic,
            smart_wins,
            random_wins,
            draws,
            round(win_rate, 2),
            round(loss_rate, 2),
            round(draw_rate, 2)
        ])

        print("Smart AI Wins:", smart_wins)
        print("Random AI Wins:", random_wins)
        print("Draws:", draws)
        print("Win Rate:", round(win_rate, 2), "%")

    with open("ai_vs_ai_results.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Heuristic",
            "Smart AI Wins",
            "Random AI Wins",
            "Draws",
            "Win Rate",
            "Loss Rate",
            "Draw Rate"
        ])

        writer.writerows(results)

    print("\nAll experiments completed!")
    print("Results saved in ai_vs_ai_results.csv")


if __name__ == "__main__":
    run_experiments()
