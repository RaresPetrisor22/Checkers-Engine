import copy
from importlib import invalidate_caches

from domain.checkersObjects import Piece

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
        jumps = self.get_all_jumps(piece.color,board)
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

    def is_valid_input(self,s):
        if len(s) != 3:
            raise InvalidInputError("Invalid input!")

        if not s[0].isdigit() or not s[2].isdigit() or s[1] != ",":
            raise InvalidInputError("Invalid input!")

        i,j = map(int,s.split(","))
        if i<0 or i>7 or j<0 or j>7:
            raise InvalidCoordinatesError("Index out of range!")

    def is_valid_piece_coords(self,i,j):
        cell = self.get_piece(i, j, self.board)
        if type(cell) != Piece or cell.color.lower() != "w":
            raise InvalidCoordinatesError("You must choose a valid piece!")



    def get_all_pieces(self,color,board):
        pieces = []
        for i in range(8):
            for j in range(8):
                cell = self.get_piece(i,j,board)
                if type(cell) is Piece and cell.color.lower() == color:
                    pieces.append(cell)
        return pieces

    def get_directions(self,piece: Piece):
        directions = []
        if piece.color.lower() == "w":
            directions.append(-1)
        if piece.color.lower() == "b":
            directions.append(1)

        if piece.is_king:
            directions = [-1, 1]

        return directions


    def get_immediate_jumps(self, pos,board):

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
                    if type(mid_piece) is Piece and mid_piece.color != piece.color:
                        jumps.append([pos,end])
        return jumps

    def get_jumps_for_piece(self, piece,board):
        jumps = []
        self.find_jump_paths(board, piece, current_path=[], all_paths=jumps)
        return jumps

    def find_jump_paths(self, board, piece, current_path, all_paths):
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


    def get_moves_for_piece(self,piece: Piece,board):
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

    def get_all_legal_moves(self,color,board):

        jumps = self.get_all_jumps(color,board)

        if len(jumps) > 0:
            return jumps

        pieces = self.get_all_pieces(color,board)
        legal_moves = []
        for piece in pieces:
            legal_moves.extend(self.get_moves_for_piece(piece,board))

        return legal_moves

    def is_game_over(self,board):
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






