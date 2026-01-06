import copy
import math

from domain.checkersObjects import Board


class AiOpponent:
    def __init__(self,services,color,depth):
        self._services = services
        self._color = color
        self._opponent_color = "w" if color=="b" else "b"
        self.depth = depth

    def minimax_algorithm(self,board_copy: Board,depth : int, max_player: bool):
        """
        Minmax algorithm for determining best move
        :param board_copy: Deepcopy of the board
        :param depth: How deep should the AI go into the future
        :param max_player: bool to switch between maximizing and minimizing player
        :return: Best move and evaluation score
        """

        if depth == 0 or self._services.is_game_over(board_copy):
            return self.evaluate_score(board_copy), None

        if max_player:
            max_eval = -math.inf
            best_move = None
            for move in self._services.get_all_legal_moves(self._color,board_copy):
                i_start, j_start = move[0]
                simulation_board = copy.deepcopy(board_copy)
                piece = self._services.get_piece(i_start,j_start,simulation_board)

                for coords in move[1:]:
                    i_end, j_end = coords
                    simulation_board.move(piece, i_end, j_end)
                    piece = self._services.get_piece(i_end, j_end, simulation_board)

                evaluation, _ = self.minimax_algorithm(simulation_board,depth-1,False)

                if evaluation > max_eval:
                    max_eval = evaluation
                    best_move = move
            return max_eval,best_move

        else:
                min_eval = math.inf
                best_move = None
                for move in self._services.get_all_legal_moves(self._opponent_color,board_copy):
                    i_start, j_start = move[0]
                    simulation_board = copy.deepcopy(board_copy)
                    piece = self._services.get_piece(i_start, j_start, simulation_board)
                    for coords in move[1:]:
                        i_end,j_end = coords
                        simulation_board.move(piece, i_end, j_end)
                        piece = self._services.get_piece(i_end,j_end,simulation_board)

                    evaluation, _ = self.minimax_algorithm(simulation_board, depth - 1, True)

                    if evaluation < min_eval:
                        min_eval = evaluation
                        best_move = move
                return min_eval, best_move

    def evaluate_score(self,board: Board) -> float:
        """
        Evaluate score by taking into consideration the number of allay pieces left and the kings
        :param board: Board
        :return: Score evaluation of the board in favor of the computer
        """
        white_pieces = self._services.get_all_pieces("w",board)
        black_pieces = self._services.get_all_pieces("b",board)
        pieces = white_pieces + black_pieces
        white_men, black_men = 0, 0
        white_kings, black_kings = 0, 0
        for piece in pieces:
            if piece.color == "b":
                if piece.is_king:
                    black_kings += 1
                else:
                    black_men += 1
            else:
                if piece.is_king:
                    white_kings += 1
                else:
                    white_men += 1

        return black_men-white_men + 3/2*(black_kings-white_kings)

    def make_best_move(self,board,depth):
        """
        Method that executes the best move chosen by the minimax algorithm
        :param board: Board
        :param depth: int
        :return: Start and end coordinates of the best move
        """
        _, best_move = self.minimax_algorithm(board, depth, True)
        i_start, j_start = best_move[0]
        piece = self._services.get_piece(i_start, j_start, board)

        for coords in best_move[1:]:
            i_end, j_end = coords
            board.move(piece, i_end, j_end)
            piece = self._services.get_piece(i_end, j_end, board)

        return i_start, j_start, i_end, j_end
