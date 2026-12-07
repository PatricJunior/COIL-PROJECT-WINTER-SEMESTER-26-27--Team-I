import pygame
from board import Board, BOARD_SIZE
from pieces import Pieces
from ui import UI

pygame.init()

screen = pygame.display.set_mode((BOARD_SIZE, BOARD_SIZE))
pygame.display.set_caption("COIL Chess Game - Team I")

clock = pygame.time.Clock()

board = Board()
pieces = Pieces()
ui = UI()


def restart_game():
    """Reset the board state and clear all UI selections."""
    global board
    board = Board()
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
                clicked_piece = board.board[row][col]

                # 1. Clicking the already selected square deselects it
                if ui.selected_square == clicked_square:
                    ui.clear_selection()

                # 2. Clicking a highlighted valid move executes the move
                elif clicked_square in ui.valid_moves and ui.selected_square is not None:
                    src_row, src_col = ui.selected_square
                    # TODO (Part B/C): Replace with move execution and turn switching from game.py
                    board.board[row][col] = board.board[src_row][src_col]
                    board.board[src_row][src_col] = None
                    ui.clear_selection()

                # 3. Clicking a piece selects it and displays valid moves
                elif clicked_piece is not None:
                    ui.selected_square = clicked_square
                    # TODO (Part C): Connect to rules.get_valid_moves(board.board, row, col)
                    # Temporary placeholder: highlights adjacent squares for UI testing
                    ui.valid_moves = [
                        (r, c) for r in range(max(0, row - 1), min(8, row + 2))
                        for c in range(max(0, col - 1), min(8, col + 2))
                        if (r, c) != (row, col)
                    ]

                # 4. Clicking an empty square with no valid move clears the selection
                else:
                    ui.clear_selection()

    # Render frame (order matters: board -> highlights -> pieces)
    board.draw(screen)
    ui.draw_highlights(screen, board.board)
    pieces.draw(screen, board.board)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()