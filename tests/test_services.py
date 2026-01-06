import unittest


from domain.checkersObjects import Board, Piece
from services.AiClass import AiOpponent
from services.services import Services, InvalidCoordinatesError, InvalidInputError, MandatoryJumpError, NotALegalMove


class TestServices(unittest.TestCase):

    def setUp(self):
        self.board = Board()
        self.services = Services(self.board)

        for i in range(8):
            for j in range(8):
                cell = self.board.board[i][j]
                if isinstance(cell, Piece):
                    self.board.board[i][j] = "."

    def test_is_game_over_white_wins(self):
        white_piece = Piece("w",False, (0, 0))
        self.board.board[0][0] = white_piece

        result = self.services.is_game_over(self.board)
        self.assertEqual(result, "You Won!!!")

    def test_is_game_over_draw(self):
        self.board.board[0][0] = Piece("w", False, (0, 0))
        self.board.board[7][7] = Piece("b", False, (7, 7))
        result = self.services.is_game_over(self.board)
        self.assertEqual(result, "It's a draw")

    def test_move_piece_normal_legal(self):
        p = Piece("w",False, (5, 0))
        self.board.board[5][0] = p

        self.services.move_piece(p, 4, 1, self.board)

        self.assertEqual(self.board.board[5][0],".")  # Old spot empty
        self.assertEqual(self.board.board[4][1], p)  # New spot occupied
        self.assertEqual(p.position, (4, 1))

    def test_move_piece_raises_mandatory_jump_error(self):


        w = Piece("w", False,(5, 0))
        b = Piece("b", False, (4, 1))
        self.board.board[5][0] = w
        self.board.board[4][1] = b


        with self.assertRaises(MandatoryJumpError):
            self.services.move_piece(w, 4, 1, self.board)

        with self.assertRaises(MandatoryJumpError):
            self.services.move_piece(w, 4, 1, self.board)

    def test_move_piece_raises_illegal_move(self):
        p = Piece("w",False, (5, 0))
        self.board.board[5][0] = p

        with self.assertRaises(NotALegalMove):
            self.services.move_piece(p, 3, 0, self.board)

    def test_get_immediate_jumps_simple(self):
        w = Piece("w",False,(5, 0))
        b = Piece("b", False, (4, 1))
        self.board.board[5][0] = w
        self.board.board[4][1] = b

        jumps = self.services.get_immediate_jumps(w.position, self.board)

        self.assertEqual(len(jumps), 1)
        self.assertEqual(jumps[0], [(5, 0), (3, 2)])

    def test_get_immediate_jumps_boundary(self):
        w = Piece("w",False, (0, 0))  # At top edge
        b = Piece("b",False, (1, 1))
        self.board.board[0][0] = w
        self.board.board[1][1] = b

        jumps = self.services.get_immediate_jumps(w.position, self.board)
        self.assertEqual(len(jumps), 0)

    def test_is_valid_input_correct(self):
        try:
            self.services.is_valid_input("5,0")
        except Exception:
            assert False

    def test_is_valid_input_wrong_format(self):
        with self.assertRaises(InvalidInputError):
            self.services.is_valid_input("50")
        with self.assertRaises(InvalidInputError):
            self.services.is_valid_input("a,b")

    def test_is_valid_input_out_of_bounds(self):
        with self.assertRaises(InvalidCoordinatesError):
            self.services.is_valid_input("9,9")


    def test_get_all_legal_moves_prioritizes_jumps(self):

        pA = Piece("w",False ,(5, 0))
        enemy = Piece("b",False, (4, 1))
        pB = Piece("w", False, (5, 4))

        self.board.board[5][0] = pA
        self.board.board[4][1] = enemy
        self.board.board[5][4] = pB

        moves = self.services.get_all_legal_moves("w", self.board)

        for move in moves:
            start_pos = move[0]
            if start_pos == (5, 4):
                self.fail("Normal move returned when a jump was available!")

        jump_found = False
        for move in moves:
            if move[0] == (5, 0):  # Check destination logic in your implementation
                jump_found = True
        self.assertTrue(jump_found)


    def test_find_jump_paths_recursion(self):


        w = Piece("w",False, (5, 0))
        b1 = Piece("b",False, (4, 1))
        b2 = Piece("b",False, (2, 1))

        self.board.board[5][0] = w
        self.board.board[4][1] = b1
        self.board.board[2][1] = b2

        paths = []
        self.services.find_jump_paths(self.board, w, [], paths)

        self.assertTrue(len(paths) > 0)

        reached_end = False
        for path in paths:
            if path[-1] == (1, 0):
                reached_end = True

        self.assertTrue(reached_end)


class TestBoard(unittest.TestCase):

    def setUp(self):

        self.board = Board()

    def test_initial_board_setup(self):
        piece_at_0_1 = self.board.board[0][1]
        self.assertIsInstance(piece_at_0_1, Piece)
        self.assertEqual(piece_at_0_1.color, "b")

        piece_at_7_0 = self.board.board[7][0]
        self.assertIsInstance(piece_at_7_0, Piece)
        self.assertEqual(piece_at_7_0.color, "w")

        self.assertEqual(self.board.board[3][0], ".")
        self.assertEqual(self.board.board[4][1], ".")

        self.assertEqual(self.board.board[0][0], "-")

    def test_move_updates_position_simple(self):
        start_r, start_c = 5, 0
        end_r, end_c = 4, 1

        piece = self.board.board[start_r][start_c]

        self.board.move(piece, end_r, end_c)

        self.assertEqual(self.board.board[start_r][start_c],".")
        self.assertEqual(self.board.board[start_r][start_c], ".")

        self.assertEqual(self.board.board[end_r][end_c], piece)
        self.assertEqual(piece.position, (end_r, end_c))

    def test_move_handles_capture(self):
        white_p = Piece("w", False, (4, 2))
        black_p = Piece("b", False, (3, 3))

        self.board.board[4][2] = white_p
        self.board.board[3][3] = black_p
        self.board.board[2][4] = "."

        self.board.move(white_p, 2, 4)

        self.assertEqual(self.board.board[4][2], ".")
        self.assertEqual(self.board.board[2][4], white_p)

        self.assertEqual(self.board.board[3][3], ".")

    def test_king_promotion_white(self):
        p = Piece("w", False, (1, 2))
        self.board.board[1][2] = p
        self.board.board[0][3] = "."

        self.board.move(p, 0, 3)

        self.assertTrue(p.is_king, )
        self.assertEqual(p.color, "W")

    def test_king_promotion_black(self):
        p = Piece("b", False, (6, 1))
        self.board.board[6][1] = p
        self.board.board[7][0] = "."

        self.board.move(p, 7, 0)

        self.assertTrue(p.is_king)
        self.assertEqual(p.color, "B")

    def test_no_promotion_mid_board(self):
        p = Piece("w", False, (5, 0))
        self.board.move(p, 4, 1)
        self.assertFalse(p.is_king)
        self.assertEqual(p.color, "w")

    def test_is_on_board(self):
        self.assertTrue(self.board.is_on_board(0, 0))
        self.assertTrue(self.board.is_on_board(7, 7))
        self.assertFalse(self.board.is_on_board(-1, 0))
        self.assertFalse(self.board.is_on_board(0, 8))
        self.assertFalse(self.board.is_on_board(8, 8))

    def test_is_empty(self):
        self.assertTrue(self.board.is_empty(3, 0))

        self.assertFalse(self.board.is_empty(0, 1))

        self.assertFalse(self.board.is_empty(0, 0))


class TestAiOpponent(unittest.TestCase):

    def setUp(self):
        self.board = Board()
        self.services = Services(self.board)
        self.ai = AiOpponent(self.services, "b", 3)

    def test_evaluate_score_initial_state(self):
        score = self.ai.evaluate_score(self.board)
        self.assertEqual(score, 0)

    def test_evaluate_score_favors_ai(self):
        self.board.board[5][0] = "."

        score = self.ai.evaluate_score(self.board)
        self.assertGreater(score, 0)


    def test_minimax_depth_zero(self):
        score, move = self.ai.minimax_algorithm(self.board, 0, True)
        self.assertEqual(score, 0)

    def test_ai_chooses_safe_move_over_death(self):
        # Scenario: AI has two choices.
        # 1. Move Left -> Gets captured (Bad)
        # 2. Move Right -> Safe (Good)
        # AI must choose Right.

        for i in range(8):
            for j in range(8):
                cell = self.board.board[i][j]
                if isinstance(cell, Piece):
                    self.board.board[i][j] = "."

        ai_piece = Piece("b", False, (4, 1))
        self.board.board[4][1] = ai_piece

        enemy_trap = Piece("w", False, (6, 1))
        self.board.board[6][1] = enemy_trap


        best_row, best_col, new_r, new_c = self.ai.make_best_move(self.board, 2)

        self.assertEqual((new_r, new_c), (5, 0)) # (5,0) safe path

if __name__ == '__main__':
    unittest.main()