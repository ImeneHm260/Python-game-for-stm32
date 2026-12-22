# NEON ROLL | Project Guide

## What is it?

Neon Roll is a retro arcade survival game set on a glowing course. Steer a luminous ball left and right to dodge neon barriers falling toward you, survive as long as possible, and beat your best score. The ball stays at a fixed height. Play with a keyboard or use roll readings from an STM32 board.

## Technology

- **Python 3.10+** for the game logic.
- **Pygame** for the window, drawing, keyboard input, sound and 60 FPS game loop.
- **PySerial** for optional STM32 communication over USB serial.
- Generated pixel-style graphics and synthesized sound; no asset downloads required.

## Project files

| File or folder | What it does |
| --- | --- |
| `main.py` | Starts Pygame and coordinates input, game updates, drawing, sound and shutdown. |
| `settings.py` | Holds screen, color, input-mode, COM-port and roll-control settings. |
| `requirements.txt` | Lists Pygame and PySerial dependencies. |
| `README.md` | Project setup, controls and hardware instructions. |
| `NEON_ROLL_Project_Guide.pdf` | Printable quick guide to the game and STM32 setup. |
| `game/` | Gameplay objects, effects, sound and interface. |
| `hardware/` | Optional STM32 serial communication. |
| `tests/` | Automated gameplay and serial-input tests. |

### Inside `game/`

- `ball.py` — ball position, horizontal movement, screen limits, glow animation and hit invulnerability.
- `obstacle.py` — glowing barrier appearance, downward movement and collision checks.
- `game_manager.py` — menu/play/pause/game-over states, obstacle spawning, lives, score, difficulty and saved best score.
- `collision.py` — checks collisions between the ball and obstacles.
- `particle.py` — short-lived particles used for hit explosions.
- `background.py` — full-screen top-down road, scrolling lane markings and neon edge lights.
- `ui.py` — score/lives display, menus, pause/game-over screens and connection status.
- `audio.py` — generates short launch, hit and game-over sounds.
- `__init__.py` — marks `game` as a Python package.

### Other folders

- `hardware/serial_manager.py` — reads STM32 telemetry on a background thread, converts roll to steering and queues supported board commands.
- `hardware/__init__.py` — marks `hardware` as a Python package.
- `tests/test_gameplay.py` — checks fixed-height ball movement, screen bounds and collision invulnerability.
- `tests/test_serial_manager.py` — checks telemetry parsing, roll dead zone, direction and sensitivity limits.
- `tests/__init__.py` — marks `tests` as a Python package.

`best_score.txt` is created at runtime when a new best score is saved; it is not needed to launch the game.

## Install and play

In PowerShell, from the project folder:

```powershell
py -m pip install -r requirements.txt
py main.py
```

The game starts in keyboard mode and works without a board. Press **Enter** to start, **Left/Right** to steer, **P** or **Esc** to pause or resume, **R** or **Enter** to retry, and **Q** to quit. Your best score is saved locally in `best_score.txt`.

## Connect an STM32

1. Connect the board to the PC through the USB-TTL adapter and check its COM port in Windows Device Manager.
2. Make sure the board sends newline-terminated readings like `T:-125,80,0`.
3. In `settings.py`, choose the mode and set the matching COM port:

   ```python
   INPUT_MODE = "stm32"
   SERIAL_PORT = "COM3"  # Replace with your board's port
   BAUD_RATE = 9600
   ```

4. Install dependencies and launch with `py main.py`. Install PySerial if it is not already present: `py -m pip install pyserial`.

The serial link is **9600 baud, 8 data bits, no parity, 1 stop bit (8N1)**. Roll is measured in tenths of a degree: negative moves left, positive moves right. Pitch and button are ignored. Adjust `ROLL_DEAD_ZONE`, `ROLL_MAX_ANGLE`, and `ROLL_SENSITIVITY` in `settings.py` to tune steering. Serial reading runs on a background thread; a missing or disconnected board will not freeze the game. Press **C** to request calibration.

The PC uses only the documented commands: `PING` on startup, `CAL` on request, `LED3=1` after a hit, and `LED6=1` at game over.

## Run the tests

```powershell
py -m unittest discover -s tests
```
