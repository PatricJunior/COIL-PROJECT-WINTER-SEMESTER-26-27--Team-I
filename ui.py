import pygame
from board import SQUARE_SIZE

# Highlight colors (R, G, B, Alpha - transparency level)
HIGHLIGHT_SELECTED = (255, 255, 0, 120)     # Yellow: currently selected piece
HIGHLIGHT_VALID_MOVE = (50, 205, 50, 120)   # Green: valid empty destination squares
HIGHLIGHT_CAPTURE = (220, 50, 50, 140)      # Red: valid capture squares


class UI:
    def __init__(self):
        self.selected_square = None  # Tuple (row, col) or None
        self.valid_moves = []        # List of tuples [(row, col), ...]

    def get_square_from_mouse(self, pos):
        """Convert mouse pixel coordinates (x, y) into board indices (row, col)."""
        x, y = pos
        col = x // SQUARE_SIZE
        row = y // SQUARE_SIZE
        if 0 <= row < 8 and 0 <= col < 8:
            return (row, col)
        return None

    def clear_selection(self):
        """Reset the currently selected square and clear highlighted moves."""
        self.selected_square = None
        self.valid_moves = []

    def draw_highlights(self, screen, board_matrix):
        """Render highlights for the selected piece and its valid moves."""
        # 1. Highlight the selected square
        if self.selected_square is not None:
            row, col = self.selected_square
            self._draw_square_overlay(screen, row, col, HIGHLIGHT_SELECTED)

        # 2. Highlight all valid destination squares
        for move_row, move_col in self.valid_moves:
            target_piece = board_matrix[move_row][move_col]
            color = HIGHLIGHT_CAPTURE if target_piece is not None else HIGHLIGHT_VALID_MOVE
            self._draw_square_overlay(screen, move_row, move_col, color)

    def _draw_square_overlay(self, screen, row, col, color):
        """Helper method to draw a semi-transparent overlay on a specific square."""
        overlay = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE), pygame.SRCALPHA)
        overlay.fill(color)
        screen.blit(overlay, (col * SQUARE_SIZE, row * SQUARE_SIZE))