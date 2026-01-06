import copy
from typing import List, Tuple, Dict

from domain.checkersObjects import Piece, Board


class NotALegalMove(Exception):
    pass

class MandatoryJumpError(Exception):
    pass

class InvalidInputError(Exception):
    pass


class InvalidCoordinatesError(Exception):
    pass


class Services:
    def __init__(self, board):
        self.board = board

    def move_piece(self, piece: Piece, new_i: int, new_j: int,board):
        """
        Method that moves a piece on the board to specified coordinates
        :param piece: Piece to be moved
        :param new_i: New row coordinate
        :param new_j: New column coordinate
        :param board: Board
        :raise NotALegalMove: Raise error with message "Not a legal move!" if move does not follow rules.
        :raise MandatoryJumpError: Raise error with message "Mandatory Jump Error! if there is a jump and it is not performed"
        """
        jumps = self.get_all_jumps(piece.color.lower(),board)
        if len(jumps) > 0:
            jump_performed = False
            for jump in jumps:
                if jump[0] == piece.position and jump[1] == (new_i, new_j):
                    jump_performed = True
            if not jump_performed:
                raise MandatoryJumpError("You have a mandatory jump to perform!")

        elif [piece.position,(new_i,new_j)] not in self.get_moves_for_piece(piece,board):
            raise NotALegalMove("Not a legal move!")

        board.move(piece,new_i,new_j)

    def get_piece(self,i,j,board):
        return board.board[i][j]

    def is_valid_input(self,s: str):
        """
        Method that checks if user input is valid
        :param s: user input
        :raise InvalidInputError: Raise error with message "Invalid input!" if user input is invalid
        :raise InvalidCoordinatesError: Raise error if user's coordinates are invalid
        """
        if len(s) != 3:
            raise InvalidInputError("Invalid input!")

        if not s[0].isdigit() or not s[2].isdigit() or s[1] != ",":
            raise InvalidInputError("Invalid input!")

        i,j = map(int,s.split(","))
        if i<0 or i>7 or j<0 or j>7:
            raise InvalidCoordinatesError("Index out of range!")

    def is_valid_piece_coords(self,i: int,j: int):
        """
        Checks if coordinates match player's piece
        :param i: Row coordinate
        :param j: Column coordinate
        :raise InvalidCoordinatesError: Raise error if user's coordinates are invalid
        """
        cell = self.get_piece(i, j, self.board)
        if type(cell) != Piece or cell.color.lower() != "w":
            raise InvalidCoordinatesError("You must choose a valid piece!")



    def get_all_pieces(self,color,board):
        pieces = []
        for i in range(8):
            for j in range(8):
                cell = self.get_piece(i,j,board)
                if type(cell) is Piece and cell.color.lower() == color.lower():
                    pieces.append(cell)
        return pieces

    def get_directions(self,piece: Piece) -> List[int]:
        """
        Method that returns the directions to which a piece can move
        :param piece: Piece
        :return: directions in which a piece can move (up or down)
        """
        directions = []
        if piece.color.lower() == "w":
            directions.append(-1)
        if piece.color.lower() == "b":
            directions.append(1)

        if piece.is_king:
            directions = [-1, 1]

        return directions


    def get_immediate_jumps(self, pos: Tuple[int,int], board: Board) -> List[Tuple[int,int]]:
        """
        Method that gets the immediate jumps of a piece
        :param pos: Row and column coordinates in a tuple
        :param board: Board
        :return: List of available jumps from piece
        """
        jumps = []
        r, c = pos
        piece = self.get_piece(r,c,board)


        directions = self.get_directions(piece)

        for dr in directions:
            for dc in [-1, 1]:
                mid = (r + dr, c + dc)
                end = (r + 2 * dr, c + 2 * dc)

                if board.is_on_board(*end) and board.is_empty(*end):
                    mid_piece = self.get_piece(*mid,board)
                    if type(mid_piece) is Piece and mid_piece.color.lower() != piece.color.lower():
                        jumps.append([pos,end])
        return jumps

    def get_jumps_for_piece(self, piece,board):
        jumps = []
        self.find_jump_paths(board, piece, current_path=[], all_paths=jumps)
        return jumps

    def find_jump_paths(self, board: Board, piece: Piece, current_path: List, all_paths: List[List[Tuple[int]]]):
        """
        Method that returns the path of available jumps from starting piece
        :param board: Board
        :param piece: Piece
        :param current_path: Current path of jumps
        :param all_paths: All possible paths
        """
        potential_jumps = self.get_immediate_jumps(piece.position,board)
        current_path.append(piece.position)

        if len(potential_jumps) == 0 and len(current_path) > 1:
            if current_path:
                all_paths.append(current_path)
            return

        for jump in potential_jumps:
            temp_board = copy.deepcopy(board)
            i,j = jump[0]
            i_new, j_new = jump[1]
            piece = self.get_piece(i,j,temp_board)
            temp_board.move(piece,i_new,j_new)


            moved_piece = self.get_piece(i_new,j_new,temp_board)
            self.find_jump_paths(temp_board, moved_piece, current_path, all_paths)

    def get_all_jumps(self,color,board):
        all_jumps = []
        pieces = self.get_all_pieces(color,board)
        for piece in pieces:
            jumps = self.get_jumps_for_piece(piece,board)
            if len(jumps) > 0:
                all_jumps.extend(jumps)
        return all_jumps


    def get_moves_for_piece(self,piece: Piece,board) -> List[List[Tuple[int]]]:
        """
        Method that gets normal moves for a piece
        :param piece: Piece
        :param board: Board
        :return: All possible moves available for this piece
        """
        moves = []

        directions = []
        if piece.color.lower() == "w":
            directions.append(-1)
        if piece.color.lower() == "b":
            directions.append(1)

        if piece.is_king:
            directions = [-1,1]

        old_i,old_j = piece.position
        for d_row in directions:
            for d_col in [-1,1]:
                new_i, new_j = old_i+d_row, old_j+d_col

                if board.is_on_board(new_i,new_j):
                    if board.is_empty(new_i,new_j):
                        moves.append([piece.position,(new_i,new_j)])

        return moves

    def get_all_legal_moves(self,color: str,board):
        """
        Method that gets all legal moves for a player
        :param color: Players color
        :param board: Board
        :return: Only jumps if jumps available else all normal moves
        """

        jumps = self.get_all_jumps(color,board)

        if len(jumps) > 0:
            return jumps

        pieces = self.get_all_pieces(color,board)
        legal_moves = []
        for piece in pieces:
            legal_moves.extend(self.get_moves_for_piece(piece,board))

        return legal_moves

    def is_game_over(self,board: Board):
        """
        Method that checks if a game is over and returns endgame message
        :param board:
        :return: Endgame message or False if game is not over
        """
        black_pieces = self.get_all_pieces("b",board)
        moves_for_black = self.get_all_legal_moves("b",board)

        moves_for_white = self.get_all_legal_moves("w", board)
        white_pieces = self.get_all_pieces("w", board)

        if len(black_pieces) == 0 or (len(moves_for_black) == 0 and len(moves_for_white) > 0):
            return "You Won!!!"
        elif len(white_pieces) == 0 or (len(moves_for_white) == 0 and len(moves_for_black) > 0):
            return "You Lost!!!"
        elif len(moves_for_black) == 0 and len(moves_for_white) == 0:
            return "It's a draw"
        else:
            return False

    def load_settings(self,filepath: str) -> Dict:
        """
        Method that loads settings from a file
        :param filepath: filepath
        :return: Settings dictionary
        """
        settings = {}

        with open(filepath, "r") as f:
            for line in f:
                if not line.strip() or line.strip().startswith("#"):
                    continue

                if "=" in line:
                    key, value = line.split("=")

                    key = key.strip()
                    value = value.strip()

                    value = value.strip('"')
                    settings[key] = value

        return settings






