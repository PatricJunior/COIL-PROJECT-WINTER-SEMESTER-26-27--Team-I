import unittest

from game import Game


class TestGame(unittest.TestCase):
    def test_initial_game_state(self):
        game = Game()
        self.assertEqual(game.current_player, "white")
        self.assertEqual(game.status, "playing")
        self.assertIsNone(game.winner)
        self.assertFalse(game.is_over())
        self.assertEqual(game.castling_rights, {"K": True, "Q": True, "k": True, "q": True})
        self.assertIsNone(game.en_passant)
        self.assertEqual(game.get_status_text(), "White to move")

    def test_turn_switching_and_en_passant_lifecycle(self):
        game = Game()
        # 1. White e2-e4 sets en passant square (5, 4)
        game.move_piece((6, 4), (4, 4))
        self.assertEqual(game.current_player, "black")
        self.assertEqual(game.en_passant, (5, 4))

        # 2. Black a7-a6 clears the previous en passant square
        game.move_piece((1, 0), (2, 0))
        self.assertEqual(game.current_player, "white")
        self.assertIsNone(game.en_passant)

    def test_en_passant_capture_via_game(self):
        game = Game()
        game.move_piece((6, 4), (4, 4))  # White e4
        game.move_piece((1, 0), (2, 0))  # Black a6
        game.move_piece((4, 4), (3, 4))  # White e5
        game.move_piece((1, 3), (3, 3))  # Black d5 -> en_passant = (2, 3)

        self.assertEqual(game.en_passant, (2, 3))
        self.assertIn((2, 3), game.get_valid_moves(3, 4))

        game.move_piece((3, 4), (2, 3))  # White exd6 e.p.
        self.assertEqual(game.board.board[2][3], "P")
        self.assertIsNone(game.board.board[3][3])
        self.assertIsNone(game.en_passant)

    def test_castling_rights_revoked_on_king_and_rook_moves(self):
        game = Game()
        # Clear white kingside path: move knight and bishop out of the way
        game.move_piece((7, 6), (5, 5))  # White Nf3
        game.move_piece((1, 0), (2, 0))  # Black a6
        game.move_piece((6, 4), (4, 4))  # White e4
        game.move_piece((2, 0), (3, 0))  # Black a5
        game.move_piece((7, 5), (4, 2))  # White Bc4
        game.move_piece((3, 0), (4, 0))  # Black a4

        # Moving white h1 rook removes only white kingside right ("K")
        game.move_piece((7, 7), (7, 6))
        self.assertFalse(game.castling_rights["K"])
        self.assertTrue(game.castling_rights["Q"])

        # Moving black king removes both black rights ("k", "q")
        game2 = Game()
        game2.move_piece((6, 4), (4, 4))
        game2.move_piece((1, 4), (3, 4))
        game2.move_piece((6, 3), (5, 3))
        game2.move_piece((0, 4), (1, 4))  # Black Ke7
        self.assertFalse(game2.castling_rights["k"])
        self.assertFalse(game2.castling_rights["q"])

    def test_fools_mate_checkmate_flow(self):
        game = Game()
        game.move_piece((6, 5), (5, 5))  # 1. f3
        game.move_piece((1, 4), (3, 4))  # 1... e5
        game.move_piece((6, 6), (4, 6))  # 2. g4
        game.move_piece((0, 3), (4, 7))  # 2... Qh4#

        self.assertEqual(game.status, "checkmate")
        self.assertEqual(game.winner, "black")
        self.assertTrue(game.is_over())
        self.assertEqual(game.get_status_text(), "Checkmate! Black wins")
        self.assertEqual(game.get_valid_moves(7, 4), [])


if __name__ == "__main__":
    unittest.main()
