# 🎮 Simple Games

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

Classic arcade games reimagined in Python! This collection features timeless favorites built with **pygame** and **turtle** graphics.

---

## 📚 Table of Contents
- [🐍 Snake Game](#-snake-game)
- [🏓 Ping Pong](#-ping-pong)
- [⚙️ Installation](#️-installation)
- [📂 Project Structure](#-project-structure)
- [📜 License](#-license)

---

## 🐍 Snake Game

The classic Snake game where you control a growing serpent, eating food and avoiding collisions!

### ✨ Features
- 🎯 **Arrow Key Controls**: Intuitive keyboard navigation
- 📊 **Score Tracking**: Real-time score display
- 🔄 **Restart Option**: Quick replay after game over
- 🎨 **Colorful Graphics**: Vibrant pygame visuals
- ⚡ **Smooth Gameplay**: Optimized frame rate

### 🎮 Controls

| Key | Action |
|-----|--------|
| `↑` | Move Up |
| `↓` | Move Down |
| `←` | Move Left |
| `→` | Move Right |
| `C` | Play Again (after game over) |
| `Q` | Quit Game |

### 🚀 How to Play

```bash
python SSNAKE.py
```

**Objective**: Eat the green food to grow your snake and increase your score. Avoid hitting the walls or yourself!

---

## 🏓 Ping Pong

A two-player Pong game featuring classic paddle-and-ball mechanics with turtle graphics.

### ✨ Features
- 👥 **Two-Player Mode**: Local multiplayer fun
- 📈 **Live Scoreboard**: Real-time score updates
- ⚾ **Realistic Physics**: Smooth ball movement and collision detection
- 🎹 **Keyboard Controls**: Easy-to-use key bindings
- 🖥️ **Retro Aesthetics**: Classic black-and-white design

### 🎮 Controls

| Player | Up | Down |
|--------|-----|------|
| **Player A** (Left) | `W` | `S` |
| **Player B** (Right) | `↑` | `↓` |

### 🚀 How to Play

```bash
python pingpong.py
```

**Objective**: Defend your side by moving your paddle to hit the ball back. First to miss loses a point!

---

## ⚙️ Installation

### Prerequisites
- Python 3.8 or higher

### Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/widgetwalker/simple-games.git
   cd simple-games
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   > **Note**: Ping Pong uses the built-in `turtle` library, so no additional installation is needed for that game.

---

## 📂 Project Structure

```text
simple-games/
├── SSNAKE.py           # 🐍 Snake game implementation
├── pingpong.py         # 🏓 Ping Pong game implementation
├── requirements.txt    # 📦 Python dependencies
├── .gitignore          # 🚫 Git ignore rules
└── README.md           # 📖 This file
```

---

## 📜 License

This project is licensed under the **MIT License** - feel free to use, modify, and distribute!

---

**Made with ❤️ by [widgetwalker](https://github.com/widgetwalker)**

*Relive the golden age of arcade gaming!* 🕹️
