import unittest

import rules
from board import Board


def empty_board():
    return [[None] * 8 for _ in range(8)]


class TestRules(unittest.TestCase):
    def test_initial_pawn_moves(self):
        board = Board().board
        # White pawn on e2 (6, 4) can move one or two squares forward
        self.assertEqual(set(rules.get_valid_moves(board, 6, 4)), {(5, 4), (4, 4)})
        # Black pawn on e7 (1, 4) can move one or two squares forward
        self.assertEqual(set(rules.get_valid_moves(board, 1, 4)), {(2, 4), (3, 4)})

    def test_pawn_capture_and_blocking(self):
        board = empty_board()
        board[7][4] = "K"
        board[0][4] = "k"
        board[4][4] = "P"
        board[3][4] = "p"  # Directly blocks forward move
        board[3][5] = "n"  # Diagonal capture target

        moves = rules.get_valid_moves(board, 4, 4)
        self.assertEqual(moves, [(3, 5)])

    def test_pinned_piece_cannot_expose_king(self):
        board = empty_board()
        board[7][4] = "K"
        board[6][4] = "R"  # Pinned along e-file
        board[0][4] = "r"  # Enemy rook pinning white rook
        board[0][0] = "k"

        # White rook can only move along the e-file (cannot leave column 4)
        moves = set(rules.get_valid_moves(board, 6, 4))
        self.assertTrue(all(col == 4 for _, col in moves))
        self.assertIn((0, 4), moves)
        self.assertNotIn((6, 5), moves)

    def test_knight_moves_and_jumping(self):
        board = Board().board
        # White knight on b1 (7, 1) can jump over pawns to a3 (5, 0) and c3 (5, 2)
        self.assertEqual(set(rules.get_valid_moves(board, 7, 1)), {(5, 0), (5, 2)})

    def test_castling_kingside_and_queenside(self):
        board = empty_board()
        board[7][4] = "K"
        board[7][0] = "R"
        board[7][7] = "R"
        board[0][4] = "k"
        rights = {"K": True, "Q": True, "k": False, "q": False}

        moves = set(rules.get_valid_moves(board, 7, 4, castling_rights=rights))
        self.assertIn((7, 6), moves)
        self.assertIn((7, 2), moves)

        # Executing kingside castling moves both king and rook
        after_kingside = rules.make_move(board, (7, 4), (7, 6))
        self.assertEqual(after_kingside[7][6], "K")
        self.assertEqual(after_kingside[7][5], "R")
        self.assertIsNone(after_kingside[7][4])
        self.assertIsNone(after_kingside[7][7])

        # Executing queenside castling moves both king and rook
        after_queenside = rules.make_move(board, (7, 4), (7, 2))
        self.assertEqual(after_queenside[7][2], "K")
        self.assertEqual(after_queenside[7][3], "R")
        self.assertIsNone(after_queenside[7][4])
        self.assertIsNone(after_queenside[7][0])

    def test_castling_disallowed_through_attacked_square_or_in_check(self):
        board = empty_board()
        board[7][4] = "K"
        board[7][7] = "R"
        board[0][0] = "k"
        board[0][5] = "r"  # Attacks f1 (7, 5), which king must cross
        rights = {"K": True, "Q": False, "k": False, "q": False}

        moves = set(rules.get_valid_moves(board, 7, 4, castling_rights=rights))
        self.assertNotIn((7, 6), moves)

        # Also disallowed when currently in check
        board[0][5] = None
        board[0][4] = "r"
        moves_in_check = set(rules.get_valid_moves(board, 7, 4, castling_rights=rights))
        self.assertNotIn((7, 6), moves_in_check)

    def test_en_passant_capture(self):
        board = empty_board()
        board[7][4] = "K"
        board[0][4] = "k"
        board[3][4] = "P"
        board[3][3] = "p"

        moves = rules.get_valid_moves(board, 3, 4, en_passant=(2, 3))
        self.assertIn((2, 3), moves)

        after = rules.make_move(board, (3, 4), (2, 3), en_passant=(2, 3))
        self.assertEqual(after[2][3], "P")
        self.assertIsNone(after[3][3])
        self.assertIsNone(after[3][4])

    def test_pawn_promotion_to_queen(self):
        board = empty_board()
        board[7][4] = "K"
        board[0][4] = "k"
        board[1][0] = "P"
        board[6][7] = "p"

        white_promo = rules.make_move(board, (1, 0), (0, 0))
        self.assertEqual(white_promo[0][0], "Q")

        black_promo = rules.make_move(board, (6, 7), (7, 7))
        self.assertEqual(black_promo[7][7], "q")

    def test_checkmate_detection(self):
        board = empty_board()
        board[0][7] = "k"
        board[1][6] = "Q"
        board[2][5] = "K"

        self.assertTrue(rules.is_in_check(board, "black"))
        self.assertTrue(rules.is_checkmate(board, "black"))
        self.assertFalse(rules.is_stalemate(board, "black"))

    def test_stalemate_detection(self):
        board = empty_board()
        board[0][7] = "k"
        board[2][6] = "Q"
        board[2][5] = "K"

        self.assertFalse(rules.is_in_check(board, "black"))
        self.assertFalse(rules.is_checkmate(board, "black"))
        self.assertTrue(rules.is_stalemate(board, "black"))


if __name__ == "__main__":
    unittest.main()
