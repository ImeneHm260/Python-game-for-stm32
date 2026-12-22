import pygame

from settings import CYAN, MAGENTA, MUTED, ORANGE, PANEL, PURPLE, RED, WHITE, YELLOW


class ArcadeUI:
    def __init__(self) -> None:
        self.font_small = pygame.font.Font(None, 12)
        self.font = pygame.font.Font(None, 17)
        self.font_large = pygame.font.Font(None, 31)
        self.font_title = pygame.font.Font(None, 38)

    @staticmethod
    def _text(surface: pygame.Surface, font: pygame.font.Font, text: str, x: int, y: int, color, centered: bool = False) -> None:
        image = font.render(text, False, color)
        rect = image.get_rect()
        if centered:
            rect.center = (x, y)
        else:
            rect.topleft = (x, y)
        surface.blit(image, rect)

    def draw_hud(self, surface: pygame.Surface, score: int, best: int, lives: int, input_label: str) -> None:
        pygame.draw.rect(surface, PANEL, (0, 0, 480, 28))
        pygame.draw.line(surface, (30, 45, 70), (0, 27), (480, 27))
        self._text(surface, self.font, "SCORE", 10, 5, MUTED)
        self._text(surface, self.font, f"{score:06d}", 10, 14, WHITE)
        self._text(surface, self.font_small, f"BEST {best:06d}", 86, 15, YELLOW)
        self._text(surface, self.font_small, input_label, 240, 16, CYAN, centered=True)
        self._text(surface, self.font, "BALL", 388, 6, MUTED)
        for index in range(3):
            color = ORANGE if index < lives else (45, 49, 66)
            pygame.draw.polygon(surface, color, ((431 + index * 14, 8), (437 + index * 14, 18), (425 + index * 14, 18)))

    def draw_menu(self, surface: pygame.Surface, best: int) -> None:
        self._panel(surface)
        self._text(surface, self.font_small, "/// NEON ARCADE COURSE ///", 240, 92, CYAN, centered=True)
        self._text(surface, self.font_title, "NEON ROLL", 240, 126, WHITE, centered=True)
        self._text(surface, self.font, "DODGE THE GLOWING BARRIERS", 240, 151, PURPLE, centered=True)
        self._text(surface, self.font, "LEFT / RIGHT  -  MOVE", 240, 190, WHITE, centered=True)
        self._text(surface, self.font, "P OR ESC  -  PAUSE", 240, 207, MUTED, centered=True)
        self._text(surface, self.font, f"PERSONAL BEST  {best:06d}", 240, 231, YELLOW, centered=True)
        self._text(surface, self.font, "PRESS ENTER TO LAUNCH", 240, 263, CYAN, centered=True)

    def draw_pause(self, surface: pygame.Surface) -> None:
        self._panel(surface, alpha=205)
        self._text(surface, self.font_large, "PAUSED", 240, 142, WHITE, centered=True)
        self._text(surface, self.font, "PRESS P OR ESC TO RESUME", 240, 174, CYAN, centered=True)

    def draw_game_over(self, surface: pygame.Surface, score: int, best: int) -> None:
        self._panel(surface)
        self._text(surface, self.font_title, "RUN OVER", 240, 122, RED, centered=True)
        self._text(surface, self.font, f"SCORE  {score:06d}", 240, 157, WHITE, centered=True)
        self._text(surface, self.font, f"BEST   {best:06d}", 240, 177, YELLOW, centered=True)
        self._text(surface, self.font, "ENTER / R  -  RETRY", 240, 213, CYAN, centered=True)
        self._text(surface, self.font_small, "ESC  -  MAIN MENU", 240, 235, MUTED, centered=True)

    def draw_connection(self, surface: pygame.Surface, status: str, mode: str) -> None:
        if mode == "stm32":
            color = CYAN if status == "CONNECTED" else ORANGE
            self._text(surface, self.font_small, f"USART1 {status}", 5, 307, color)
        else:
            self._text(surface, self.font_small, "ARCADE TRACK", 5, 307, MAGENTA)

    @staticmethod
    def _panel(surface: pygame.Surface, alpha: int = 225) -> None:
        shade = pygame.Surface((440, 220), pygame.SRCALPHA)
        shade.fill((8, 13, 30, alpha))
        surface.blit(shade, (20, 58))
        pygame.draw.rect(surface, (49, 70, 103), (20, 58, 440, 220), 1)
