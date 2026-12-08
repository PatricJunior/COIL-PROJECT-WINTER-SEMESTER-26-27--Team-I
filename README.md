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
├── README.md
├── requirements.txt
│
└── assets/
    └── pieces/
        ├── white-king.png
        ├── white-queen.png
        ├── white-rook.png
        ├── white-bishop.png
        ├── white-knight.png
        ├── white-pawn.png
        ├── black-king.png
        ├── black-queen.png
        ├── black-rook.png
        ├── black-bishop.png
        ├── black-knight.png
        └── black-pawn.png
```

Additional modules will be added as the project develops.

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

## ♟️ Current Development Status

**Status: In Development**

### ✅ Completed – Part A: Chessboard and Pieces

The first version of the chessboard has been successfully implemented and published on GitHub.

Completed features:

- An 8×8 chessboard with alternating light and dark squares.
- A graphical game window created with Pygame.
- All 32 chess pieces displayed using PNG images.
- Correct starting positions for White and Black.
- Separate Python modules for the chessboard and piece rendering.

The game currently displays the initial chess position. Piece movement and game rules are not yet implemented.

### 🚧 Planned Features

- Player turns (White and Black).
- Mouse-based piece selection and movement.
- Legal move validation.
- Check and checkmate detection.
- Visual highlighting of selected pieces.
- Restart functionality.
- Integration and testing of all components.

## 🚀 Installation and Running the Game

### 1. Requirements

- Python 3.14
- Pygame Community Edition

### 2. Clone the Repository

```bash
git clone <repository-url>
cd <repository-folder>
```

Replace the placeholders with the repository URL and local folder name.

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

The `requirements.txt` file should contain:

```text
pygame-ce>=2.5.8,<3
```

### 4. Run the Game

```bash
python main.py
```

A Pygame window should open and display the chessboard with all pieces in their starting positions.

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
| 5 | Chess rules and legal moves | Planned |
| 6 | User interface and interactions | Planned |
| 7 | Integration and testing | Planned |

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
