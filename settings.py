"""Configuration for Neon Roll."""

WIDTH = 480
HEIGHT = 320
SCALE = 2
FPS = 60
WINDOW_SIZE = (WIDTH * SCALE, HEIGHT * SCALE)
TITLE = "NEON ROLL // ARCADE COURSE"

# Select "keyboard" for hardware-free play or "stm32" for roll control.
INPUT_MODE = "keyboard"
SERIAL_PORT = "COM3"
BAUD_RATE = 9600
ROLL_DEAD_ZONE = 18
ROLL_MAX_ANGLE = 350
ROLL_SENSITIVITY = 1.0

BACKGROUND = (5, 8, 20)
PANEL = (11, 17, 36)
WHITE = (235, 244, 255)
MUTED = (105, 129, 163)
CYAN = (73, 235, 224)
MAGENTA = (255, 75, 186)
YELLOW = (255, 211, 91)
ORANGE = (255, 122, 76)
RED = (255, 76, 105)
PURPLE = (173, 116, 255)

BEST_SCORE_FILE = "best_score.txt"
