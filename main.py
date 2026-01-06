from UI.gui_pygame import GUI
from UI.ui import UI
from domain.checkersObjects import Board
from services.AiClass import AiOpponent
from services.services import Services


def main():
    board = Board()
    services = Services(board)

    config = services.load_settings("settings.properties")

    ui_type = config.get("ui")
    difficulty = config.get("difficulty")
    music_setting = config.get("music")
    depth_map = {"easy": 1, "medium": 3, "hard": 5}
    ai_depth = depth_map.get(difficulty)

    ai_opponent = AiOpponent(services,"b",ai_depth)

    if ui_type == "gui":

        if music_setting == "on":
            gui = GUI(services, ai_opponent, "w",True)
        else:
            gui = GUI(services, ai_opponent, "w", False)


        gui.run_game()
    else:
        console = UI(services,"w", ai_opponent)
        console.run()


if __name__ == "__main__":
    main()
