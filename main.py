from UI.gui_pygame import GUI
from UI.ui import UI
from domain.checkersObjects import Board
from services.AiClass import AiOpponent
from services.services import Services


def main():
    board = Board()
    services = Services(board)
    ai_opponent = AiOpponent(services,"b",5)
    ui = GUI(services,ai_opponent,"w")
    ui.run_game()


if __name__ == "__main__":
    main()
