from minimax import get_best_move
import pygame
import sys

pygame.init()

ROWS = 6
COLS = 7
CELL_SIZE = 100
WIDTH = COLS * CELL_SIZE
HEIGHT = (ROWS + 1) * CELL_SIZE

BLUE = (20, 70, 180)
BLACK = (0, 0, 0)
RED = (230, 40, 40)
YELLOW = (250, 220, 20)
WHITE = (255, 255, 255)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Connect Four AI Project")

font = pygame.font.SysFont("Arial", 35)
small_font = pygame.font.SysFont("Arial", 22)

board = [[0 for _ in range(COLS)] for _ in range(ROWS)]

current_player = 1
game_over = False
winner = 0


def draw_board():
    screen.fill(BLACK)

    for c in range(COLS):
        pygame.draw.rect(
            screen, BLUE,
            (c * CELL_SIZE, CELL_SIZE,
             CELL_SIZE, ROWS * CELL_SIZE)
        )

        for r in range(ROWS):
            color = BLACK

            if board[r][c] == 1:
                color = RED
            elif board[r][c] == 2:
                color = YELLOW

            pygame.draw.circle(
                screen, color,
                (c * CELL_SIZE + CELL_SIZE // 2,
                 (r + 1) * CELL_SIZE + CELL_SIZE // 2),
                40
            )

    if not game_over:
        message = "RED TURN" if current_player == 1 else "YELLOW TURN"
        color = RED if current_player == 1 else YELLOW
    elif winner == 0:
        message = "DRAW! Press R to restart"
        color = WHITE
    else:
        message = "RED WINS!" if winner == 1 else "YELLOW WINS!"
        message += " Press R to restart"
        color = RED if winner == 1 else YELLOW

    text = small_font.render(message, True, color)
    screen.blit(text, (10, 15))

    pygame.display.update()


def get_valid_row(col):
    for r in range(ROWS - 1, -1, -1):
        if board[r][col] == 0:
            return r
    return -1


def check_winner(player):
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]

    for r in range(ROWS):
        for c in range(COLS):
            if board[r][c] != player:
                continue

            for dr, dc in directions:
                count = 0

                for i in range(4):
                    nr = r + dr * i
                    nc = c + dc * i

                    if 0 <= nr < ROWS and 0 <= nc < COLS:
                        if board[nr][nc] == player:
                            count += 1

                if count == 4:
                    return True

    return False


def restart_game():
    global board, current_player, game_over, winner

    board = [[0 for _ in range(COLS)] for _ in range(ROWS)]
    current_player = 1
    game_over = False
    winner = 0


running = True

while running:
    draw_board()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                restart_game()

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:

            col = event.pos[0] // CELL_SIZE

            if 0 <= col < COLS:
                row = get_valid_row(col)

                if row != -1:
                    board[row][col] = current_player

                    if check_winner(current_player):
                        winner = current_player
                        game_over = True

                    elif all(board[0][c] != 0 for c in range(COLS)):
                        game_over = True

                    else:
                        current_player = 3 - current_player
                          
    if current_player == 2 and not game_over:

        col = get_best_move(board, depth=4, heuristic="H4")
        
        if col is not None:
            row = get_valid_row(col)

            if row != -1:
                board[row][col] = 2

                if check_winner(2):
                    winner = 2
                    game_over = True

                elif all(board[0][c] != 0 for c in range(COLS)):
                    game_over = True

                else:
                    current_player = 1


pygame.quit()
sys.exit()
