# Python Tetris Game

A graphical Tetris game developed using Python and Pygame, featuring a main menu, gameplay screen, help section, background music, and interactive buttons.

## Features

- Graphical main menu with Play, Help, and Quit options
- Classic Tetris gameplay with randomly generated pieces
- Move and rotate falling pieces
- Score tracking and level progression
- Automatic line clearing
- Pause and resume functionality
- Background music with playback controls
- Game-over screen displaying the final score and level
- Restart, Back, and Quit buttons

## Technologies Used

- Python
- Pygame

## Getting Started

### Prerequisites

- Python 3
- Pygame

### Installation

Clone the repository:

```bash
git clone https://github.com/MeghanaPampana/Python-Tetris-Game.git
cd Python-Tetris-Game
```

Create and activate a virtual environment:

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### Run the Game

```bash
python main.py
```

## Controls

| Input | Action |
|---|---|
| Left Arrow | Move piece left |
| Right Arrow | Move piece right |
| Up Arrow | Rotate piece |
| Down Arrow | Speed up falling |
| P | Pause / Resume |
| M | Toggle background music |
| Mouse | Navigate menu and game buttons |

## Project Structure

```text
Python-Tetris-Game/
├── assets/
│   ├── audio/
│   │   └── tetris.mp3
│   ├── fonts/
│   │   ├── font1.ttf
│   │   ├── font2.ttf
│   │   └── heading.ttf
│   └── images/
│       ├── main_bg.jpg
│       ├── help_bg.png
│       ├── rect_bg.png
│       └── purple_bg.png
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Purpose

Created as a programming project to practise Python programming, object-oriented concepts, game development, and event handling using Pygame.