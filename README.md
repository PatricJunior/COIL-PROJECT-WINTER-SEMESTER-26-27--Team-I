# ♟️ COIL Project – Winter Semester 2026/2027 | Team I

## 📖 About the Project

This project is part of the course **English for Computer Scientists** at Bochum University of Applied Sciences during the winter semester 2026/2027.

As part of the **Collaborative Online International Learning (COIL)** program, students from Germany and Poland are working together to develop a computer game.

Our team decided to create a **chess game using Python and Pygame**.

The project aims to improve our programming skills, teamwork, problem-solving abilities, and communication in English.

## 🎯 Project Objectives

Our main objectives are to:

- Develop a functional chess game in Python.
- Create a graphical user interface using Pygame.
- Implement the official movement rules for chess pieces.
- Allow two players to play against each other locally.
- Practice software development with Git and GitHub.
- Improve international teamwork and communication skills.

## 🛠️ Technologies

| Technology | Purpose |
|---|---|
| Python 3.14 | Programming language |
| Pygame Community Edition 2.5.8 | Game graphics and interface |
| Git | Version control |
| GitHub | Team collaboration and source code management |
| Visual Studio Code | Development environment |

## 👥 Team Members and Responsibilities

### 🇩🇪 Bochum University of Applied Sciences

**Patric Junior Souop Tchinda Kouam – Part A: Chessboard and Pieces**
- Create the 8×8 chessboard.
- Load and display the chess piece images.
- Set the initial positions of all pieces.

**Taha Kalem – Part B: Game Logic and Coordination**
- Implement player turns.
- Connect piece movements with the game rules.
- Support the integration of game components.

### 🇵🇱 Adam Mickiewicz University

**Szymon Kowalski – Part C: Chess Rules**
- Implement legal piece movements.
- Prevent illegal moves.
- Implement check and checkmate detection.

**Konrad Kleinszmidt – Part D: User Interface and Testing**
- Implement mouse interactions.
- Highlight selected pieces and possible moves.
- Add a restart function.
- Test the game and report bugs.

Although we have individual responsibilities, we work together and support each other throughout development.

## 📁 Project Structure

```text
COIL-Chess-Game/
│
├── main.py
├── board.py
├── pieces.py
├── game.py
├── rules.py
├── ui.py
├── README.md
├── requirements.txt
│
├── tests/
│   ├── test_game.py
│   └── test_rules.py
│
└── assets/
    ├── pieces/
    │   ├── white-king.png
    │   ├── white-queen.png
    │   ├── white-rook.png
    │   ├── white-bishop.png
    │   ├── white-knight.png
    │   ├── white-pawn.png
    │   ├── black-king.png
    │   ├── black-queen.png
    │   ├── black-rook.png
    │   ├── black-bishop.png
    │   ├── black-knight.png
    │   └── black-pawn.png
    └── screenshots/
        ├── start-board.png
        ├── valid-moves.png
        └── checkmate.png
```

### Module Overview

- `main.py` – Application entry point, Pygame event loop, rendering pipeline, game-over overlay, and restart handling (`R` key).
- `board.py` – Board constants, 8×8 board matrix initialization, and chessboard rendering.
- `pieces.py` – Loads, scales, and draws the chess piece PNG sprites.
- `game.py` – Manages game state, player turns, castling rights, en passant state, and status updates.
- `rules.py` – Implements legal move calculation, check/checkmate/stalemate detection, castling, en passant, and pawn promotion.
- `ui.py` – Translates mouse clicks to board coordinates and renders selection, valid move, and capture highlights.
- `tests/` – Automated unit tests (`unittest`) covering `rules.py` and `game.py`.

## 🎨 Chess Piece Images – Credits and License

The chess piece images used in this project were downloaded from [Green Chess](https://greenchess.net/info.php?item=downloads).

According to the Green Chess website, these images are available for free use, redistribution, and modification under Creative Commons Attribution and ShareAlike conditions.

The standard chess piece images are based on chess graphics from Wikipedia, with modifications provided by Green Chess.

**Image credits:**
- **Source:** [Green Chess – Download Images](https://greenchess.net/info.php?item=downloads)
- **Original artwork:** Wikipedia chess piece contributors
- **Adaptations:** Green Chess
- **License conditions:** Creative Commons – Attribution and ShareAlike
- **Usage in this project:** Chess piece graphics displayed using Python and Pygame

We acknowledge and thank the original creators and Green Chess for making these resources available.

The chess piece images retain their original licensing conditions, independently of the source code of this project.

## 📸 Screenshots

| Starting Position | Move & Capture Highlights | Checkmate Overlay |
|---|---|---|
| ![Starting board](assets/screenshots/start-board.png) | ![Valid move and capture highlights](assets/screenshots/valid-moves.png) | ![Checkmate game-over overlay](assets/screenshots/checkmate.png) |

## ♟️ Current Development Status

**Status: Core Game Implemented (Parts A–D Completed)**

All planned core components have been implemented and integrated into a playable local two-player chess game.

### ✅ Completed – Part A: Chessboard and Pieces

- An 8×8 chessboard with alternating light and dark squares (`board.py`).
- A graphical game window (`640×640`) created with Pygame (`main.py`).
- All 32 chess pieces loaded and displayed using scaled PNG images (`pieces.py`).
- Correct starting positions for White and Black.

### ✅ Completed – Part B: Game Logic and Coordination

- Alternating player turns starting with White (`game.py`).
- Tracking of castling rights and temporary en passant target squares (`game.py`).
- Coordination of board state, move execution, and game status (`playing`, `check`, `checkmate`, `stalemate`).

### ✅ Completed – Part C: Chess Rules

- Legal movement rules for all pieces (pawn, rook, knight, bishop, queen, king) in `rules.py`.
- Prevention of illegal moves that would leave the player's own king in check.
- Special rules: kingside and queenside castling, en passant captures, and automatic pawn promotion to a queen.
- Check, checkmate, and stalemate detection.

### ✅ Completed – Part D: User Interface and Controls

- Mouse-based piece selection, deselection, and move execution (`ui.py`, `main.py`).
- Visual square highlights for the selected piece (yellow), valid destination squares (green), and captures (red).
- Dynamic window title displaying the current turn or check/game-over status.
- Game-over overlay for checkmate and stalemate, plus instant game restart by pressing `R`.

## 🚀 Installation and Running the Game

### 1. Requirements

- Python 3.14
- Pygame Community Edition

### 2. Clone the Repository

```bash
git clone https://github.com/PatricJunior/COIL-PROJECT-WINTER-SEMESTER-26-27--Team-I.git
cd COIL-PROJECT-WINTER-SEMESTER-26-27--Team-I
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

The `requirements.txt` file pins:

```text
pygame-ce==2.5.8
```

### 4. Run the Game

```bash
python main.py
```

A Pygame window (`640×640`) will open and display the chessboard with all pieces in their starting positions. Click a piece to highlight its legal moves, click a highlighted square to move, and press `R` at any time to restart the game.

### 5. Run Automated Tests

Unit tests for `rules.py` and `game.py` are located in `tests/` and use Python's built-in `unittest` module:

```bash
python -m unittest discover -s tests -v
```

## ⚠️ Known Limitations

- **Automatic Pawn Promotion:** Pawns reaching the opposite back rank automatically promote to a queen (no selection menu for rook, bishop, or knight).
- **Additional Draw Rules:** Draws are currently detected via stalemate only; the 50-move rule, threefold repetition, and insufficient material are not implemented.
- **En Passant Highlight Color:** En passant target squares are highlighted in green instead of red because the destination square itself is empty prior to the capture.

## 🤝 Collaboration and Version Control

We use GitHub to manage our source code and collaborate during development.

Our workflow includes:

- Working on assigned game components.
- Sharing code updates through GitHub.
- Reviewing and testing new features.
- Discussing technical challenges during team meetings.
- Integrating individual contributions into the complete game.

## 📈 Development Progress

| Phase | Description | Status |
|---|---|---|
| 1 | Project planning and technology selection | Completed |
| 2 | Task distribution and GitHub setup | Completed |
| 3 | Chessboard and initial piece positions | Completed |
| 4 | Game logic and player turns | Completed |
| 5 | Chess rules and legal moves | Completed |
| 6 | User interface and interactions | Completed |
| 7 | Integration and testing | Completed |

## 🎓 Learning Outcomes

Through this international project, we aim to improve:

- Python programming and game development.
- Software design and debugging.
- Version control with Git and GitHub.
- International teamwork and project management.
- Communication in English.
- Collaborative problem-solving.

---

**Team I | COIL Project | Winter Semester 2026/2027**

*Bochum University of Applied Sciences 🇩🇪 × Adam Mickiewicz University 🇵🇱*
