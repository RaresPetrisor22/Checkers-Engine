from typing import Tuple


class Board:
    def __init__(self):
        """
        Initializes the 8x8 checkers board with pieces in their starting positions.

        Black pieces ('b') are placed on the first three rows, and White pieces ('w')
        are placed on the last three rows, only on dark squares.
        """
        self._board = [[0 for x in range(8)] for y in range(8)]
        for i in range(8):
            for j in range(8):
                if (i+j) % 2 == 0:
                    self._board[i][j] = "-"
                else:
                    if i<=2:
                        piece = Piece("b",False,(i,j))
                        self._board[i][j] = piece
                    elif 2 < i < 5:
                        self._board[i][j] = "."
                    else:
                        piece = Piece("w",False,(i,j))
                        self._board[i][j] = piece

    @property
    def board(self):
        return self._board

    def move(self, piece, new_i, new_j):
        """
        Method that moves the piece on the board to the new coordinates
        It also removes enemy piece if there is a jump

        :param piece: Piece to be moved
        :param new_i: New row number
        :param new_j: New column number
        """

        self._board[new_i][new_j] = piece
        old_i, old_j = piece.position
        piece.position = (new_i, new_j)
        self._board[old_i][old_j] = "."

        if abs(new_i - old_i) == 2:
            mid_piece_i = (new_i + old_i) // 2
            mid_piece_j = (new_j + old_j) // 2
            self.board[mid_piece_i][mid_piece_j] = "."

        if not piece.is_king and piece.color == "w" and new_i==0:
            piece.is_king = True
            piece.color = "W"

        if not piece.is_king and piece.color == "b" and new_i==7:
            piece.is_king = True
            piece.color = "B"

    def is_empty(self,i,j):
        return self._board[i][j]=="."

    def is_opp_piece(self,old_color,i,j):
        if type(self._board[i][j]) == Piece:
            return self._board[i][j] != old_color
        return False

    def is_on_board(self,i,j):
        return not (i<0 or i>7 or j<0 or j>7)

    def __str__(self):
        """
        Creates a visual string representation of the board grid with coordinates.
        :return: A formatted string containing the 8x8 grid with borders and labels.
        """
        board_str =  "     0     1     2     3     4     5     6     7"
        board_str += "\n"
        board_str += "  ┌─────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┐"
        board_str += "\n"

        for i in range(8):
            row = f"{i} "

            for j in range(8):
                row += "│"
                if self._board[i][j] == ".":
                    row += "     "
                else:
                    row += "  "
                    if type(self._board[i][j]) is not str:
                        row += self._board[i][j].color
                    else:
                        row += self._board[i][j]
                    row += "  "
            row += "│"

            board_str += row
            board_str += "\n"
            if i<7:
                board_str +="  ├─────┼─────┼─────┼─────┼─────┼─────┼─────┼─────┤"
                board_str += "\n"

        board_str += "  └─────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┘"

        return board_str


class Piece:
    def __init__(self,color: str,is_king: bool,position: Tuple[int,int]):
        self.color = color
        self.is_king = is_king
        self.position = position



