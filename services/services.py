from domain.checkersObjects import Piece

class NotALegalMove(Exception):
    pass

class MandatoryJumpError(Exception):
    pass

class Services:
    def __init__(self, board):
        self.board = board

    def move_piece(self, piece: Piece, new_i: int, new_j: int,board):
        jumps = self.get_all_jumps(piece.color,board)
        if len(jumps) > 0:
            if [piece.position,(new_i, new_j)] not in jumps:
                raise MandatoryJumpError("You have a mandatory jump to perform!")
        elif [piece.position,(new_i,new_j)] not in self.get_moves_for_piece(piece,board):
            raise NotALegalMove("Not a legal move!")

        if not piece.is_king and piece.color == "w" and new_i==7:
            piece.is_king = True
            piece.color = "W"

        if not piece.is_king and piece.color == "b" and new_i==0:
            piece.is_king = True
            piece.color = "B"

        board.move(piece,new_i,new_j)

    def get_piece(self,i,j,board):
        return board.board[i][j]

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


    def get_jumps_for_piece(self, pos,board):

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

    def get_all_jumps(self,color,board):
        all_jumps = []
        pieces = self.get_all_pieces(color,board)
        for piece in pieces:
            jumps = self.get_jumps_for_piece(piece.position,board)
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
            return "White Won!!!"
        elif len(white_pieces) == 0 or (len(moves_for_white) == 0 and len(moves_for_black) > 0):
            return "Black Won!!!"
        elif len(moves_for_black) == 0 and len(moves_for_white) == 0:
            return "It's a draw"
        else:
            return None






