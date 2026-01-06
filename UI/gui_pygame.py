import pygame
import time
from domain.checkersObjects import Piece
from services.services import NotALegalMove, MandatoryJumpError, InvalidCoordinatesError, InvalidInputError

BROWN = (111, 78, 55)
BEIGE = (245,222,179)
WHITE = (255, 255, 255)
BLACK = (40, 40, 43)
BLACK2 = (52, 52, 52)
GREY = (137, 148, 153)
RED2 = (165, 42, 42)
RED = (136, 8, 8)
GOLD = (218,165,32)
ROSE = (255, 245, 238,72)

class GUI:
    def __init__(self,services,ai_player,turn):
        pygame.init()

        self.services = services
        self.ai_player = ai_player
        self.turn = turn
        self.board = self.services.board
        self.valid_moves_for_selected = []

        self.window = pygame.display.set_mode((800, 800))
        pygame.display.set_caption("Checkers")
        icon = pygame.image.load('images/icon.jpg')
        pygame.display.set_icon(icon)

    def draw_board(self):
        self.window.fill(BROWN)
        for row in range(8):
            for col in range(row % 2,8,2):
                pygame.draw.rect(self.window,BEIGE,(col*100,row*100,100,100))

    def draw_pieces(self):
        for row in range(8):
            for col in range(8):
                piece = self.services.get_piece(row, col, self.board)
                if isinstance(piece, Piece):
                    radius = 37
                    center_x = col * 100 + 50
                    center_y = row * 100 + 50

                    color = BLACK if piece.color == "b" else RED
                    border_color = (123, 24, 24) if piece.color == "w" else (27, 18, 18)
                    inner_color = RED2 if piece.color == "w" else BLACK2

                    pygame.draw.circle(self.window, border_color, (center_x, center_y), radius + 3)
                    pygame.draw.circle(self.window,color,(center_x,center_y),radius)
                    pygame.draw.circle(self.window, inner_color, (center_x, center_y), radius - 12)

                    if piece.is_king:
                        pygame.draw.circle(self.window, GOLD, (center_x, center_y), radius - 17)

    def draw_valid_moves(self, moves):
        for move in moves:
            dest = move[1]
            row = dest[0]
            col = dest[1]
            center_x = col * 100 + 50
            center_y = row * 100 + 50

            circle_surface = pygame.Surface((100, 100), pygame.SRCALPHA)
            pygame.draw.circle(circle_surface, ROSE, (50,50), 35)
            self.window.blit(circle_surface, (col*100,row*100))

    def update(self):
        self.draw_board()
        self.draw_pieces()
        self.draw_valid_moves(self.valid_moves_for_selected)
        pygame.display.update()




    def run_game(self):

        run = True

        while run:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False


            self.update()


