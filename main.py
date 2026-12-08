import pygame
from game import Game
from board import BOARD_SIZE
from pieces import Pieces
from ui import UI

pygame.init()

screen = pygame.display.set_mode((BOARD_SIZE, BOARD_SIZE))
pygame.display.set_caption("COIL Chess Game - Team I")

clock = pygame.time.Clock()

game = Game()
pieces = Pieces()
ui = UI()


def restart_game():
    """Start a new game and clear all UI selections."""
    global game
    game = Game()
    ui.clear_selection()
    print("Game restarted!")


running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Restart the game when the 'R' key is pressed
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                restart_game()

        # Handle left mouse button clicks
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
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

    # Render frame (order matters: board -> highlights -> pieces)
    game.board.draw(screen)
    ui.draw_highlights(screen, game.board.board)
    pieces.draw(screen, game.board.board)

    pygame.display.set_caption(f"COIL Chess Game - Team I | {game.current_player} to move")

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
