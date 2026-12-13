# Running Man

A friendly running game for children aged 5–10, built with Python and Pygame. Pick a Cat or a Dog, jump over the fires and work through 100 levels.

## Demo photos

| Home | Level map |
|---|---|
| ![Home screen](docs/screenshots/home.png) | ![Level map](docs/screenshots/levels.png) |

| Running | Backgrounds |
|---|---|
| ![Game screen](docs/screenshots/game.png) | ![Backgrounds screen](docs/screenshots/backgrounds.png) |

![Mini games menu](docs/screenshots/minigames.png)

## Features

- **Two runners:** choose the Cat or the Dog on the home screen.
- **100 levels:** jump, survive, score and combined tasks on a scrolling map.
- **Easy controls:** jump with Space, the Up arrow or a mouse click.
- **Cheerful animations:** balloons, dust puffs, praise pop-ups, and confetti and stars when you win.
- **Backgrounds:** spend coins to unlock new scenes.
- **Mini games:** Bubble Shooter and Snakes & Ladders.
- **Saved progress:** coins, best distance and unlocked levels are kept between games.

## Install on Linux (Ubuntu or Debian)

You don't need Python or any other setup. The files are in `build/Linux`:

- `install.sh`
- `runningman_1.0.deb`

1. Download both files into the same folder.
2. Open a terminal in that folder.
3. Run:

   ```
   bash install.sh
   ```

4. Enter your password when asked. Nothing shows while you type it, which is normal.
5. Open **Running Man** from your apps menu, or run `/build/Linux/runningman_1.0.deb`.

To remove the game:

```
sudo apt remove runningman
```

## For Windows

Directly run `/build/Windows/RunningMan.exe`

**If something goes wrong**

- **"Could not get lock":** the system is installing updates. Wait a few minutes and try again.
- **"Unsandboxed" note during install:** you can ignore it if the install finishes.
- **Package architecture error:** this package was built for a different type of processor.

## Run from source code

You need Python 3.10 or newer.

1. Open a terminal in the project folder (the one with `main.py`).
2. Install the libraries:

   ```
   pip install -r requirements.txt
   ```

   If `pygame` fails to install on a very new Python version, use `pip install pygame-ce` instead.
3. Check that the `assets` folder (images and audio) and the `data` folder (saved progress) are next to `main.py`.
4. Start the game:

   ```
   python main.py
   ```

## Controls

| Action | Control |
|---|---|
| Jump | Space, Up arrow or mouse click |
| Pause | Pause button, top right |
| Move along the level map | Drag, mouse wheel, Left/Right arrows or the on-screen buttons |
| Change runner | Arrows on the home screen |

## Project layout

```text
Running man 2/
├── main.py                              # Game entry point
├── requirements.txt                     # Python dependencies (pygame, Pillow)
├── .gitignore                           # Ignored Python/IDE artifacts
├── README.md                            # Project documentation
│
├── src/
│   ├── paths.py                         # Asset & data directory path helpers
│   ├── database.py                      # SQLite persistence for player, levels & backgrounds
│   ├── screens/
│   │   ├── loading.py                   # Welcome / loading screen
│   │   ├── home.py                      # Main menu & character selection
│   │   ├── levels.py                    # Level map & selection
│   │   ├── backgrounds.py               # Background shop & selection
│   │   └── information.py               # How-to-play popup
│   └── games/
│       ├── runner_game.py               # Main endless-runner gameplay
│       ├── minigames_menu.py            # Mini-games selection screen
│       ├── bubble_shooter.py            # Mini-game 1: Bubble Shooter
│       └── snakes_ladders.py            # Mini-game 2: Snakes & Ladders
│
├── assets/
│   ├── audio/                           # Music and sound effects (.mp3)
│   └── images/
│       ├── backgrounds/                 # Level, menu, and unlockable backgrounds
│       ├── characters/                  # Cat and Dog animation sprites
│       │   ├── cat/
│       │   └── dog/
│       ├── effects/                     # Fire obstacles & celebration fireworks
│       │   ├── fire/
│       │   └── fireworks/
│       ├── loading/                     # Splash screen images
│       ├── minigames/                   # Assets for mini-games
│       │   ├── menu/
│       │   ├── bubble_shooter/
│       │   └── snakes_ladders/
│       ├── ui/                          # Buttons, icons, bars, and overlays
│       └── unused/                      # Extra unused images preserved safely
│
├── data/
│   └── game_data.db                     # SQLite database (player state, level & background unlocks)
│
└── build
    ├── windows
    │    └── RunningMan.exe              # exe file for windows users
    └── Linux
         ├── runningman_1.0.deb          # deb file for linux users
         └── install.sh                  # Install the libraries for linux
```