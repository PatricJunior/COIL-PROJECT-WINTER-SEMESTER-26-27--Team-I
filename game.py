from board import Board


class Game:

    def __init__(self):
        self.board = Board()
        self.current_player = "white"   # White always starts

    def get_color(self, piece):
        """Return 'white', 'black' or None for an empty square."""
        if piece is None:
            return None
        if piece.isupper():
            return "white"
        return "black"

    def is_own_piece(self, row, col):
        """True if the square holds a piece of the player whose turn it is."""
        piece = self.board.board[row][col]
        return self.get_color(piece) == self.current_player

    def get_valid_moves(self, row, col):
        # TODO (Part C): replace with rules.get_valid_moves(self.board.board, row, col)
        # Placeholder: adjacent squares, but never onto your own pieces
        moves = []
        for r in range(max(0, row - 1), min(8, row + 2)):
            for c in range(max(0, col - 1), min(8, col + 2)):
                if (r, c) != (row, col) and not self.is_own_piece(r, c):
                    moves.append((r, c))
        return moves

    def move_piece(self, start, target):
        """Move a piece and hand the turn to the other player."""
        start_row, start_col = start
        target_row, target_col = target
        self.board.board[target_row][target_col] = self.board.board[start_row][start_col]
        self.board.board[start_row][start_col] = None
        self.switch_turn()

    def switch_turn(self):
        if self.current_player == "white":
            self.current_player = "black"
        else:
            self.current_player = "white"
