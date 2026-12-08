import pygame
from game import Game
from board import BOARD_SIZE
from pieces import Pieces
from ui import UI

pygame.init()

screen = pygame.display.set_mode((BOARD_SIZE, BOARD_SIZE))
pygame.display.set_caption("COIL Chess Game - Team I")

clock = pygame.time.Clock()
font_big = pygame.font.Font(None, 64)
font_small = pygame.font.Font(None, 32)

game = Game()
pieces = Pieces()
ui = UI()


def restart_game():
    """Start a new game and clear all UI selections."""
    global game
    game = Game()
    ui.clear_selection()
    print("Game restarted!")


def draw_game_over(screen, message):
    """Darken the board and show the result in the middle of the window."""
    overlay = pygame.Surface((BOARD_SIZE, BOARD_SIZE), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 150))
    screen.blit(overlay, (0, 0))

    title = font_big.render(message, True, (255, 255, 255))
    hint = font_small.render("Press R to play again", True, (220, 220, 220))
    center = BOARD_SIZE // 2
    screen.blit(title, title.get_rect(center=(center, center - 20)))
    screen.blit(hint, hint.get_rect(center=(center, center + 30)))


running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Restart the game when the 'R' key is pressed
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                restart_game()

        # Handle left mouse button clicks (ignored once the game is over)
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not game.is_over():
            clicked_square = ui.get_square_from_mouse(event.pos)

            if clicked_square is not None:
                row, col = clicked_square

                # 1. Clicking the already selected square deselects it
                if ui.selected_square == clicked_square:
                    ui.clear_selection()

                # 2. Clicking a highlighted valid move executes the move and switches turns
                elif clicked_square in ui.valid_moves and ui.selected_square is not None:
                    game.move_piece(ui.selected_square, clicked_square)
                    ui.clear_selection()

                # 3. Clicking your own piece selects it and displays valid moves
                elif game.is_own_piece(row, col):
                    ui.selected_square = clicked_square
                    ui.valid_moves = game.get_valid_moves(row, col)

                # 4. Anything else clears the selection
                else:
                    ui.clear_selection()

    # Render frame (order matters: board -> highlights -> pieces -> game over)
    game.board.draw(screen)
    ui.draw_highlights(screen, game.board.board)
    pieces.draw(screen, game.board.board)

    if game.is_over():
        draw_game_over(screen, game.get_status_text())

    pygame.display.set_caption(f"COIL Chess Game - Team I | {game.get_status_text()}")

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
