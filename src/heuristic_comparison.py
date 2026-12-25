
import csv
from minimax import get_best_move_for_player, get_valid_moves, drop_piece, winning_move, is_terminal

HEURISTICS = ["H1", "H2", "H3", "H4"]
GAMES_PER_MATCH = 100

ROWS = 6
COLS = 7
HUMAN = 1
AI = 2


def create_board():
    return [[0 for _ in range(COLS)] for _ in range(ROWS)]


def get_next_open_row(board, col):
    for row in range(ROWS - 1, -1, -1):
        if board[row][col] == 0:
            return row
    return None


def play_game(heuristic_a, heuristic_b, game_number):
    board = create_board()

    if game_number % 2 == 0:
        current_player = AI
    else:
        current_player = HUMAN

    while True:

        if current_player == AI:
            col = get_best_move_for_player(
                board,
                AI,
                depth=4,
                heuristic=heuristic_a
            )
        else:
            col = get_best_move_for_player(
                board,
                HUMAN,
                depth=4,
                heuristic=heuristic_b
            )

        if col is None or col not in get_valid_moves(board):
            return "Draw"

        row = get_next_open_row(board, col)
        drop_piece(board, row, col, current_player)

        if winning_move(board, current_player):
            if current_player == AI:
                return "A"
            else:
                return "B"

        if is_terminal(board):
            return "Draw"

        current_player = HUMAN if current_player == AI else AI


def run_comparison():
    results = []

    print("Starting Heuristic Comparison...")
    print("Games per matchup:", GAMES_PER_MATCH)

    for i in range(len(HEURISTICS)):
        for j in range(i + 1, len(HEURISTICS)):
            heuristic_a = HEURISTICS[i]
            heuristic_b = HEURISTICS[j]

            a_wins = 0
            b_wins = 0
            draws = 0

            print("\nTesting", heuristic_a, "vs", heuristic_b)

            for game in range(GAMES_PER_MATCH):
                result = play_game(heuristic_a, heuristic_b, game)

                if result == "A":
                    a_wins += 1
                elif result == "B":
                    b_wins += 1
                else:
                    draws += 1

            a_rate = (a_wins / GAMES_PER_MATCH) * 100
            b_rate = (b_wins / GAMES_PER_MATCH) * 100
            draw_rate = (draws / GAMES_PER_MATCH) * 100

            print(heuristic_a, "Wins:", a_wins)
            print(heuristic_b, "Wins:", b_wins)
            print("Draws:", draws)

            results.append([
                heuristic_a,
                heuristic_b,
                GAMES_PER_MATCH,
                a_wins,
                b_wins,
                draws,
                round(a_rate, 2),
                round(b_rate, 2),
                round(draw_rate, 2)
            ])

    with open("heuristic_comparison_results.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Heuristic A",
            "Heuristic B",
            "Total Games",
            "A Wins",
            "B Wins",
            "Draws",
            "A Win Rate",
            "B Win Rate",
            "Draw Rate"
        ])

        writer.writerows(results)

    print("\nAll comparisons completed!")
    print("Results saved in heuristic_comparison_results.csv")


if __name__ == "__main__":
    run_comparison()
