
import os
from datetime import datetime
import pygame
import sys
import csv
from minimax import get_best_move, get_valid_moves, get_next_open_row, winning_move

pygame.init()

WIDTH = 1120
HEIGHT = 820
ROWS = 6
COLS = 7
CELL = 88

BOARD_X = 40
BOARD_Y = 190
BOARD_WIDTH = COLS * CELL
BOARD_HEIGHT = ROWS * CELL

PANEL_X = 700
PANEL_WIDTH = 380

BG = (12, 17, 30)
PANEL = (23, 31, 49)
BOARD_COLOR = (29, 65, 135)
BOARD_LIGHT = (48, 100, 190)
BLUE = (48, 125, 255)
RED = (255, 76, 91)
YELLOW = (255, 205, 65)
WHITE = (240, 245, 255)
MUTED = (145, 160, 185)
GREEN = (65, 210, 150)
DARK = (10, 15, 27)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Connect Four | AI Arena")

clock = pygame.time.Clock()

title_font = pygame.font.SysFont("Arial", 42, bold=True)
font = pygame.font.SysFont("Arial", 25, bold=True)
small_font = pygame.font.SysFont("Arial", 18)
tiny_font = pygame.font.SysFont("Arial", 15)

HEURISTICS = ["H1", "H2", "H3", "H4"]

selected_heuristic = "H4"
preferred_starter = 1
match_number = 1

human_wins = 0
ai_wins = 0
draws = 0

state = "menu"
board = []
current_player = 1
starting_player = 1
winner = 0
game_over = False
hover_col = -1
results_saved = False


def create_board():
    return [[0 for _ in range(COLS)] for _ in range(ROWS)]


def draw_text(text, font_obj, color, x, y, center=False):
    surface = font_obj.render(str(text), True, color)

    if center:
        rect = surface.get_rect(center=(x, y))
        screen.blit(surface, rect)
    else:
        screen.blit(surface, (x, y))



def draw_button(rect, text, selected=False, color=BLUE):

    mouse = pygame.mouse.get_pos()
    hovered = rect.collidepoint(mouse)

    if selected:
        fill = tuple(
            int(PANEL[i] * 0.25 + color[i] * 0.75)
            for i in range(3)
        )
        border = color

    elif hovered:
        fill = (39, 58, 88)
        border = color

    else:
        fill = PANEL
        border = (65, 85, 115)

    pygame.draw.rect(
        screen,
        fill,
        rect,
        border_radius=12
    )

    pygame.draw.rect(
        screen,
        border,
        rect,
        3 if selected else 2,
        border_radius=12
    )

    draw_text(
        text,
        small_font,
        WHITE,
        rect.centerx,
        rect.centery,
        True
    )


def draw_background():
    screen.fill(BG)

    pygame.draw.circle(screen, (18, 33, 60), (40, 50), 180)
    pygame.draw.circle(screen, (20, 35, 62), (1080, 760), 220)

    pygame.draw.line(
        screen, (35, 50, 75),
        (0, 115), (WIDTH, 115), 2
    )


def draw_header():
    draw_text("CONNECT FOUR", title_font, WHITE, 40, 35)
    draw_text(
        "AI ARENA  |  MINIMAX + ALPHA-BETA PRUNING",
        tiny_font,
        MUTED,
        43,
        88
    )


def draw_board():
    board_rect = pygame.Rect(
        BOARD_X,
        BOARD_Y,
        BOARD_WIDTH,
        BOARD_HEIGHT
    )

    pygame.draw.rect(
        screen,
        (5, 10, 22),
        board_rect.move(0, 9),
        border_radius=20
    )

    pygame.draw.rect(
        screen,
        BOARD_COLOR,
        board_rect,
        border_radius=20
    )

    pygame.draw.rect(
        screen,
        BOARD_LIGHT,
        board_rect,
        3,
        border_radius=20
    )

    for r in range(ROWS):
        for c in range(COLS):

            cx = BOARD_X + c * CELL + CELL // 2
            cy = BOARD_Y + r * CELL + CELL // 2

            pygame.draw.circle(
                screen,
                (12, 23, 45),
                (cx, cy + 3),
                34
            )

            if board[r][c] == 1:
                pygame.draw.circle(screen, RED, (cx, cy), 32)
                pygame.draw.circle(
                    screen, (255, 155, 160),
                    (cx - 9, cy - 10), 9
                )

            elif board[r][c] == 2:
                pygame.draw.circle(screen, YELLOW, (cx, cy), 32)
                pygame.draw.circle(
                    screen, (255, 239, 170),
                    (cx - 9, cy - 10), 9
                )

            else:
                pygame.draw.circle(
                    screen, (8, 17, 34),
                    (cx, cy), 31
                )


def draw_hover():
    if state != "playing" or current_player != 1:
        return

    if 0 <= hover_col < COLS:

        cx = BOARD_X + hover_col * CELL + CELL // 2
        cy = BOARD_Y - 38

        pygame.draw.circle(screen, RED, (cx, cy), 22)
        pygame.draw.circle(screen, WHITE, (cx - 6, cy - 7), 5)


def draw_sidebar():
    panel_rect = pygame.Rect(PANEL_X, 145, PANEL_WIDTH, 570)

    pygame.draw.rect(
        screen,
        PANEL,
        panel_rect,
        border_radius=20
    )

    pygame.draw.rect(
        screen,
        (48, 65, 95),
        panel_rect,
        2,
        border_radius=20
    )

    draw_text("MATCH STATUS", font, WHITE, PANEL_X + 25, 170)

    draw_text(
        "MATCH " + str(match_number),
        small_font,
        MUTED,
        PANEL_X + 25,
        215
    )

    draw_text(
        "HEURISTIC: " + selected_heuristic,
        small_font,
        GREEN,
        PANEL_X + 25,
        250
    )

    pygame.draw.line(
        screen, (55, 70, 95),
        (PANEL_X + 25, 290),
        (PANEL_X + PANEL_WIDTH - 25, 290), 2
    )

    draw_text("PLAYERS", font, WHITE, PANEL_X + 25, 315)

    pygame.draw.circle(screen, RED, (PANEL_X + 42, 375), 13)
    draw_text("HUMAN", small_font, WHITE, PANEL_X + 70, 363)

    pygame.draw.circle(screen, YELLOW, (PANEL_X + 42, 425), 13)
    draw_text("AI PLAYER", small_font, WHITE, PANEL_X + 70, 413)

    if state == "playing":
        if current_player == 1:
            status = "YOUR TURN"
            status_color = RED
        else:
            status = "AI THINKING..."
            status_color = YELLOW
    else:
        status = "MATCH FINISHED"
        status_color = GREEN

    pygame.draw.rect(
        screen,
        DARK,
        (PANEL_X + 25, 470, PANEL_WIDTH - 50, 55),
        border_radius=10
    )

    draw_text(
        status,
        font,
        status_color,
        PANEL_X + PANEL_WIDTH // 2,
        497,
        True
    )

    pygame.draw.line(
        screen, (55, 70, 95),
        (PANEL_X + 25, 550),
        (PANEL_X + PANEL_WIDTH - 25, 550), 2
    )

    draw_text("EXPERIMENT SCORE", font, WHITE, PANEL_X + 25, 570)

    draw_text(
        "Human: " + str(human_wins),
        small_font,
        RED,
        PANEL_X + 30,
        620
    )

    draw_text(
        "AI: " + str(ai_wins),
        small_font,
        YELLOW,
        PANEL_X + 150,
        620
    )

    draw_text(
        "Draws: " + str(draws),
        small_font,
        MUTED,
        PANEL_X + 30,
        660
    )


def draw_menu():
    draw_background()
    draw_header()

    pygame.draw.rect(
        screen, PANEL,
        (230, 145, 660, 600),
        border_radius=22
    )

    draw_text(
        "GAME CONFIGURATION",
        title_font,
        WHITE,
        WIDTH // 2,
        195,
        True
    )

    draw_text(
        "Select the first player",
        font,
        MUTED,
        WIDTH // 2,
        270,
        True
    )

    human_button = pygame.Rect(300, 305, 235, 65)
    ai_button = pygame.Rect(585, 305, 235, 65)

    draw_button(
        human_button,
        "HUMAN FIRST",
        preferred_starter == 1,
        RED
    )

    draw_button(
        ai_button,
        "AI FIRST",
        preferred_starter == 2,
        YELLOW
    )

    draw_text(
        "Select AI Heuristic",
        font,
        MUTED,
        WIDTH // 2,
        425,
        True
    )

    for i, heuristic in enumerate(HEURISTICS):
        rect = pygame.Rect(270 + i * 150, 460, 130, 60)

        draw_button(
            rect,
            heuristic,
            selected_heuristic == heuristic,
            GREEN
        )

    start_button = pygame.Rect(380, 575, 360, 75)

    draw_button(
        start_button,
        "START GAME",
        False,
        GREEN
    )

    draw_text(
        "Starting player automatically alternates after each match.",
        tiny_font,
        MUTED,
        WIDTH // 2,
        690,
        True
    )


def draw_game():
    draw_background()
    draw_header()
    draw_board()
    draw_hover()
    draw_sidebar()

    if state == "finished":
        draw_result_overlay()

    pygame.display.flip()


def draw_result_overlay():

    # Transparent background overlay
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 55))
    screen.blit(overlay, (0, 0))

    # Popup panel with transparency
    rect = pygame.Rect(300, 300, 520, 240)

    popup = pygame.Surface(
        (rect.width, rect.height),
        pygame.SRCALPHA
    )

    pygame.draw.rect(
        popup,
        (*PANEL, 190),
        popup.get_rect(),
        border_radius=20
    )

    screen.blit(popup, rect.topleft)

    pygame.draw.rect(
        screen,
        BLUE,
        rect,
        3,
        border_radius=20
    )

    if winner == 1:
        message = "YOU WIN!"
        color = RED

    elif winner == 2:
        message = "AI WINS!"
        color = YELLOW

    else:
        message = "IT'S A DRAW!"
        color = WHITE

    draw_text(
        message,
        title_font,
        color,
        WIDTH // 2,
        365,
        True
    )

    draw_text(
        "Match " + str(match_number) + " completed",
        small_font,
        MUTED,
        WIDTH // 2,
        415,
        True
    )

    next_button = pygame.Rect(430, 460, 250, 55)

    draw_button(
        next_button,
        "NEXT MATCH",
        False,
        GREEN
    )
    

def start_match():
    global board, current_player, starting_player
    global winner, state, game_over, results_saved

    board = create_board()

    if match_number % 2 == 1:
        starting_player = preferred_starter
    else:
        starting_player = 3 - preferred_starter

    current_player = starting_player
    winner = 0
    game_over = False
    results_saved = False
    state = "playing"


def finish_match(result):
    global human_wins, ai_wins, draws
    global state, winner, results_saved

    if results_saved:
        return

    winner = result

    if result == 1:
        human_wins += 1
    elif result == 2:
        ai_wins += 1
    else:
        draws += 1

    state = "finished"
    results_saved = True

    save_results()


def save_results():

    file_name = "human_vs_ai_match_history.csv"

    file_exists = os.path.exists(file_name)

    if winner == 1:
        result = "Human"
    elif winner == 2:
        result = "AI"
    else:
        result = "Draw"

    with open(file_name, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists or os.path.getsize(file_name) == 0:
            writer.writerow([
                "Date and Time",
                "Match Number",
                "Heuristic",
                "Starting Player",
                "Winner",
                "Human Wins",
                "AI Wins",
                "Draws"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            match_number,
            selected_heuristic,
            "Human" if starting_player == 1 else "AI",
            result,
            human_wins,
            ai_wins,
            draws
        ])

    print("Match history saved!")




def make_move(col, player):
    global current_player

    valid_moves = get_valid_moves(board)

    if col not in valid_moves:
        return

    row = get_next_open_row(board, col)

    if row is None:
        return

    board[row][col] = player

    if winning_move(board, player):
        finish_match(player)
        return

    if not get_valid_moves(board):
        finish_match(0)
        return

    current_player = 3 - player


def next_match():
    global match_number

    match_number += 1
    start_match()


running = True

while running:

    if state == "menu":
        draw_menu()
        pygame.display.flip()

    elif state == "playing":
        draw_game()

        if current_player == 2:

            draw_text(
                "AI is calculating its move...",
                small_font,
                YELLOW,
                BOARD_X,
                150
            )

            pygame.display.flip()

            pygame.time.wait(250)

            col = get_best_move(
                board,
                depth=4,
                heuristic=selected_heuristic
            )

            if col is not None:
                make_move(col, 2)

    elif state == "finished":
        draw_game()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                state = "menu"

            if event.key == pygame.K_n and state == "finished":
                next_match()

        if event.type == pygame.MOUSEMOTION:
            if state == "playing":
                hover_col = (event.pos[0] - BOARD_X) // CELL

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            mouse = event.pos

            if state == "menu":

                human_button = pygame.Rect(300, 305, 235, 65)
                ai_button = pygame.Rect(585, 305, 235, 65)
                start_button = pygame.Rect(380, 575, 360, 75)

                if human_button.collidepoint(mouse):
                    preferred_starter = 1

                elif ai_button.collidepoint(mouse):
                    preferred_starter = 2

                for i, heuristic in enumerate(HEURISTICS):
                    rect = pygame.Rect(270 + i * 150, 460, 130, 60)

                    if rect.collidepoint(mouse):
                        selected_heuristic = heuristic

                if start_button.collidepoint(mouse):
                    match_number = 1
                    human_wins = 0
                    ai_wins = 0
                    draws = 0
                    start_match()

            elif state == "playing":

                if current_player == 1:
                    if BOARD_X <= mouse[0] < BOARD_X + BOARD_WIDTH:
                        col = (mouse[0] - BOARD_X) // CELL
                        make_move(col, 1)

            elif state == "finished":

                next_button = pygame.Rect(390, 460, 250, 55)

                if next_button.collidepoint(mouse):
                    next_match()

    clock.tick(60)


pygame.quit()
sys.exit()
