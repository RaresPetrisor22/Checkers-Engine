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
    def __init__(self,services,ai_player,turn,music):
        pygame.init()

        self.services = services
        self.ai_player = ai_player
        self.turn = turn
        self.board = self.services.board
        self.valid_moves_for_selected = []
        self.selected_piece = None
        self.music = music

        self.window = pygame.display.set_mode((800, 800))
        self.font = pygame.font.SysFont('arial', 80, bold=True)
        pygame.display.set_caption("Checkers")
        icon = pygame.image.load('images/icon.jpg')
        pygame.display.set_icon(icon)

        self.move_sound = pygame.mixer.Sound('sounds/move.wav')
        self.game_over_sound = pygame.mixer.Sound('sounds/game_over.wav')
        self.capture_sound = pygame.mixer.Sound('sounds/capture.wav')
        self.king_sound = pygame.mixer.Sound('sounds/king.wav')
        self.move_sound.set_volume(0.4)

        if self.music:
            pygame.mixer.music.load('sounds/soundtrack.mp3')
            pygame.mixer.music.set_volume(0.3)
            pygame.mixer.music.play(-1)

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

                    color = BLACK if piece.color.lower() == "b" else RED
                    border_color = (123, 24, 24) if piece.color.lower() == "w" else (27, 18, 18)
                    inner_color = RED2 if piece.color.lower() == "w" else BLACK2

                    pygame.draw.circle(self.window, border_color, (center_x, center_y), radius + 3)
                    pygame.draw.circle(self.window,color,(center_x,center_y),radius)
                    pygame.draw.circle(self.window, inner_color, (center_x, center_y), radius - 12)

                    if piece.is_king:
                        pygame.draw.circle(self.window, GOLD, (center_x, center_y), radius - 17)

    def draw_valid_moves(self, moves):
        for move in moves:
            row = move[0]
            col = move[1]

            circle_surface = pygame.Surface((100, 100), pygame.SRCALPHA)
            pygame.draw.circle(circle_surface, ROSE, (50,50), 35)
            self.window.blit(circle_surface, (col*100,row*100))

    def update(self):
        self.draw_board()
        self.draw_pieces()
        self.draw_valid_moves(self.valid_moves_for_selected)
        pygame.display.update()

    def get_row_col_from_mouse(self, pos):
        x, y = pos
        row = y // 100
        col = x // 100
        return row, col

    def change_turn(self):
        self.selected_piece = None
        self.valid_moves_for_selected = []
        if self.turn == "b":
            self.turn = "w"
        else:
            self.turn = "b"

    def handle_click(self, pos):
        row, col = self.get_row_col_from_mouse(pos)
        clicked_piece = self.services.get_piece(row, col, self.board)

        if isinstance(clicked_piece, Piece) and clicked_piece.color.lower() == self.turn:
            self.selected_piece = clicked_piece
            all_legal_moves = self.services.get_all_legal_moves(self.turn, self.board)
            self.valid_moves_for_selected = []

            for move in all_legal_moves:
                start_pos, end_pos = move[0], move[1]
                if start_pos == self.selected_piece.position:
                    self.valid_moves_for_selected.append(end_pos)
            return

        if self.selected_piece:
            if (row,col) in self.valid_moves_for_selected:
                try:
                    old_row, old_col = self.selected_piece.position
                    self.services.move_piece(self.selected_piece, row, col, self.board)

                    if abs(row-old_row) == 2:
                        self.capture_sound.play()
                    else:
                        self.move_sound.play()

                    if row == 0:
                        self.king_sound.play()

                    jumps = self.services.get_immediate_jumps((row, col),self.board)
                    if abs(row-old_row) == 2 and len(jumps) > 0:

                        self.valid_moves_for_selected = []
                        for jump in jumps:
                            self.valid_moves_for_selected.append(jump[1])
                        self.update()

                    else:
                        self.change_turn()

                except MandatoryJumpError as e:
                    print(e)
                except NotALegalMove as e:
                    print(e)

    def draw_game_over(self, winner_text):
        overlay = pygame.Surface((800, 800))
        overlay.set_alpha(128)
        overlay.fill((0, 0, 0))
        self.window.blit(overlay, (0, 0))


        text_surface = self.font.render(winner_text, True, WHITE)


        text_rect = text_surface.get_rect(center=(800 // 2, 800 // 2))

        self.window.blit(text_surface, text_rect)
        pygame.display.update()




    def run_game(self):

        run = True

        while run:
            clock = pygame.time.Clock()
            run = True

            while run:
                clock.tick(60)

                if self.turn == "b":
                    self.update()
                    pygame.time.wait(500)


                    old_row, old_col, new_row, new_col = self.ai_player.make_best_move(self.board, self.ai_player.depth)

                    if new_row == 7:
                        self.king_sound.play()

                    if abs(new_row-old_row) == 2:
                        self.capture_sound.play()
                    else:
                        self.move_sound.play()

                    self.change_turn()


                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        run = False

                    if event.type == pygame.MOUSEBUTTONDOWN and self.turn == "w":
                        pos = pygame.mouse.get_pos()
                        self.handle_click(pos)

                endgame = self.services.is_game_over(self.board)
                if endgame:
                    self.update()
                    if self.music:
                        pygame.mixer.music.fadeout(1000)
                    pygame.time.delay(500)

                    # Show the Game Over text
                    self.draw_game_over(endgame)
                    self.game_over_sound.play()

                    pygame.time.delay(8500)
                    run = False
                    break

                self.update()

            pygame.quit()


