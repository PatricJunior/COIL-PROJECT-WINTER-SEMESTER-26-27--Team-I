from board import Board
import rules


class Game:

    def __init__(self):
        self.board = Board()
        self.current_player = "white"   # White always starts
        self.status = "playing"         # "playing", "check", "checkmate" or "stalemate"
        self.winner = None
        # Castling is allowed until the king or the matching rook has moved
        self.castling_rights = {"K": True, "Q": True, "k": True, "q": True}
        # Square a pawn can capture en passant on (only right after a double step)
        self.en_passant = None

    def get_color(self, piece):
        """Return 'white', 'black' or None for an empty square."""
        return rules.get_color(piece)

    def is_own_piece(self, row, col):
        """True if the square holds a piece of the player whose turn it is."""
        piece = self.board.board[row][col]
        return self.get_color(piece) == self.current_player

    def is_over(self):
        return self.status in ("checkmate", "stalemate")

    def get_valid_moves(self, row, col):
        """Legal moves for the piece on (row, col), using the rules from rules.py."""
        if self.is_over():
            return []
        return rules.get_valid_moves(
            self.board.board, row, col, self.castling_rights, self.en_passant
        )

    def move_piece(self, start, target):
        """Execute a move, update the game state and hand the turn to the other player."""
        start_row, start_col = start
        target_row, target_col = target
        piece = self.board.board[start_row][start_col]

        self.board.board = rules.make_move(self.board.board, start, target, self.en_passant)
        self._update_castling_rights(piece, start, target)

        # A pawn double step makes en passant possible for exactly one move
        if piece.upper() == "P" and abs(target_row - start_row) == 2:
            self.en_passant = ((start_row + target_row) // 2, start_col)
        else:
            self.en_passant = None

        self.switch_turn()
        self._update_status()

    def switch_turn(self):
        if self.current_player == "white":
            self.current_player = "black"
        else:
            self.current_player = "white"

    def _update_castling_rights(self, piece, start, target):
        # Moving the king removes both castling rights of that color
        if piece == "K":
            self.castling_rights["K"] = self.castling_rights["Q"] = False
        elif piece == "k":
            self.castling_rights["k"] = self.castling_rights["q"] = False

        # A rook leaving or being captured on its corner removes that side
        corners = {(7, 7): "K", (7, 0): "Q", (0, 7): "k", (0, 0): "q"}
        for square in (start, target):
            if square in corners:
                self.castling_rights[corners[square]] = False

    def _update_status(self):
        """Check whether the player to move is in check, checkmate or stalemate."""
        board = self.board.board
        player = self.current_player
        if rules.is_checkmate(board, player, self.castling_rights, self.en_passant):
            self.status = "checkmate"
            self.winner = rules.opponent(player)
        elif rules.is_stalemate(board, player, self.castling_rights, self.en_passant):
            self.status = "stalemate"
        elif rules.is_in_check(board, player):
            self.status = "check"
        else:
            self.status = "playing"

    def get_status_text(self):
        """Short text for the window title / game-over message."""
        if self.status == "checkmate":
            return f"Checkmate! {self.winner.capitalize()} wins"
        if self.status == "stalemate":
            return "Stalemate! It's a draw"
        if self.status == "check":
            return f"{self.current_player.capitalize()} is in check"
        return f"{self.current_player.capitalize()} to move"
