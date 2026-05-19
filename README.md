# :video_game: Checkers Engine

A playable game of **Checkers (English draughts)** where a human faces off against a computer opponent driven by the **minimax algorithm**. The game can be played through a graphical interface built with **pygame** or through a text-based console interface, and the computer can be set to one of three difficulty levels.

> :mortar_board: This is a **first year university project**

---

## Features

- **Human vs. Computer** play on a standard 8x8 board.
- **Minimax AI** with three difficulty levels (the deeper it searches, the stronger it plays).
- **Two interchangeable interfaces** that share the exact same game logic:
  - a polished **pygame GUI** with piece highlighting, move/capture/king/game-over sound effects, and background music;
  - a **console UI** that renders the board as ASCII art.
- **Full rules enforcement**: forced (mandatory) captures, multi-jump chains, king promotion, and king movement in both directions.
- **Input validation** that protects the program against malformed or out-of-range user input.
- **PyUnit test suite** covering the non-trivial domain, services, and AI methods.
- **Configurable** at startup through a simple `settings.properties` file.

---

## How it plays

- The **human is White (`w`)** and moves first; the **computer is Black (`b`)**.
- Captures are **mandatory**: if a jump is available, you must take it, and chained multi-jumps are followed to the end.
- A man that reaches the far row is **promoted to a king** (shown with a gold centre in the GUI, and as an uppercase `W`/`B` in the console).
- The game ends when a side has no pieces left or no legal moves; the result is reported as a win, a loss, or a draw.

In the GUI, click one of your pieces to highlight its legal destinations, then click a highlighted square to move.

---

## Architecture

The project is object oriented and follows a **layered architecture** with a clean separation of concerns:

```
Checkers Engine/
├── main.py                       # Entry point: loads settings and wires the layers together
├── settings.properties           # User configuration (UI, difficulty, music)
│
├── domain/
│   └── checkersObjects.py        # Board and Piece — board state, moves, promotion, rendering
│
├── services/
│   ├── services.py               # Game rules: legal moves, jumps, validation, win detection
│   └── AiClass.py                # AiOpponent — minimax search and board evaluation
│
├── UI/
│   ├── ui.py                     # Console (text) user interface
│   └── gui_pygame.py             # pygame graphical user interface
│
├── tests/
│   └── test_services.py          # PyUnit tests for the domain, services, and AI
│
├── images/                       # Window icon
└── sounds/                       # Move, capture, king, game-over effects and soundtrack
```

- **Domain layer** (`domain/`) holds the core data structures — the `Board` and the `Piece` — and knows how to apply a move, capture a jumped piece, and promote a king.
- **Services layer** (`services/`) contains all the game logic: generating legal moves, computing single and chained jumps, validating user input, detecting the end of the game, and the `AiOpponent`.
- **UI layer** (`UI/`) contains both front-ends. Each one talks only to the services layer, so the *same* engine drives both the console and the GUI.

### The AI

`AiOpponent` (in `services/AiClass.py`) uses the **minimax algorithm** to look ahead a fixed number of moves. Each leaf position is scored by `evaluate_score`, which compares the number of men and kings on each side (a king is worth more than a man). The maximizing player is the computer; the minimizing player is the human. The chosen difficulty maps directly to the **search depth**:

| Difficulty | Search depth |
|------------|:------------:|
| `easy`     | 1            |
| `medium`   | 3            |
| `hard`     | 5            |

---

## Configuration

Game options are read from `settings.properties` at startup:

```properties
ui = "gui"          # "console" or "gui"
difficulty = "hard" # "easy", "medium", or "hard"
music = "on"        # "on" or "off" (GUI only)
```

Edit this file to switch between the graphical and console interfaces, change the computer's strength, or toggle the background music.

---

## Getting started

### Requirements

- Python 3 (developed with Python 3.13)
- [`pygame`](https://www.pygame.org/) — only needed for the graphical interface

```bash
pip install pygame
```

### Run the game

```bash
python main.py
```

The interface and difficulty are taken from `settings.properties`.

### Run the tests

```bash
python -m unittest discover tests
```

---

## License

Created as a first year university assignment for educational purposes.
