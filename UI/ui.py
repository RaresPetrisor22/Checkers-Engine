from services.services import NotALegalMove, MandatoryJumpError, InvalidCoordinatesError, InvalidInputError


class UI:
    def __init__(self,services,turn,ai_opp):
        self._services = services
        self._turn = turn
        self._ai_opp=ai_opp

    def run(self):
        while True:
            print(self._services.board)
            game_over = self._services.is_game_over(self._services.board)
            if game_over:
                print("""
                ╔════════════════╗
                ║   GAME  OVER   ║
                ╚════════════════╝
                """)
                print(game_over)
                return

            if self._turn == "w":
                try:
                    i,j, jump_occurred = self.players_turn()

                    piece = self._services.get_piece(i,j,self._services.board)
                    jumps = self._services.get_jumps_for_piece(piece, self._services.board)

                    if len(jumps) == 0:
                        self._turn = "b"
                    elif jump_occurred:
                        self._turn = "w"
                        print("One more jump available!")
                except NotALegalMove as e:
                    print(e)
                except MandatoryJumpError as e:
                    print(e)
                except InvalidInputError as e:
                    print(e)
                except InvalidCoordinatesError as e:
                    print(e)
            else:
                self.ai_turn()



    def players_turn(self):
        source_pos = input("Coords of piece you want to move (seperated by comma): ").strip().replace(" ","")
        dest_pos = input("Where to move piece: ").strip().replace(" ","")

        self._services.is_valid_input(source_pos)
        self._services.is_valid_input(dest_pos)

        i, j = map(int, source_pos.split(","))
        self._services.is_valid_piece_coords(i,j)


        piece = self._services.get_piece(i, j, self._services.board)
        i_new, j_new = map(int, dest_pos.split(","))

        jump_occurred = False
        # jumps = self._services.get_jumps_for_piece(piece, self._services.board)
        jumps = []
        self._services.move_piece(piece, i_new, j_new, self._services.board)
        if len(jumps) > 0:
            jump_occurred = True
        self._turn = "b"
        return i_new,j_new,jump_occurred


    def ai_turn(self):
        self._turn = "w"
        i_start, j_start, i_end, j_end = self._ai_opp.make_best_move(self._services.board,self._ai_opp.depth)


        print(f"AI moved piece ({i_start},{j_start}) to ({i_end},{j_end})\n")






