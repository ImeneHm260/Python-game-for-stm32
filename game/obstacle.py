import math
import random

import pygame

from settings import CYAN, MAGENTA, PURPLE, YELLOW


OBSTACLE_COLORS = (CYAN, MAGENTA, PURPLE, YELLOW)


class Obstacle:
    def __init__(self, x: float, width: int, height: int, speed: float) -> None:
        self.x = x
        self.y = -height - 2
        self.width = width
        self.height = height
        self.speed = speed
        self.color = random.choice(OBSTACLE_COLORS)
        self.phase = random.uniform(0, math.tau)

    def update(self, dt: float) -> None:
        self.y += self.speed * dt
        self.phase += dt * 5

    def draw(self, surface: pygame.Surface) -> None:
        rect = pygame.Rect(0, 0, self.width, self.height)
        rect.center = (round(self.x), round(self.y))
        glow = pygame.Surface((self.width + 12, self.height + 12), pygame.SRCALPHA)
        pulse = 0.78 + (math.sin(self.phase) + 1) * 0.11
        tint = (*self.color, int(38 * pulse))
        pygame.draw.rect(glow, tint, (0, 0, self.width + 12, self.height + 12), border_radius=5)
        surface.blit(glow, (rect.left - 6, rect.top - 6))
        pygame.draw.rect(surface, (23, 24, 51), rect, border_radius=3)
        pygame.draw.rect(surface, self.color, rect, 2, border_radius=3)
        inset = rect.inflate(-8, -6)
        if inset.width > 0 and inset.height > 0:
            pygame.draw.rect(surface, (*self.color, 90), inset, border_radius=2)
        pygame.draw.line(
            surface,
            (235, 247, 255),
            (rect.left + 5, rect.top + 3),
            (rect.right - 5, rect.top + 3),
            1,
        )

    def collides_with(self, x: float, y: float, radius: float) -> bool:
        rect = pygame.Rect(0, 0, self.width, self.height)
        rect.center = (self.x, self.y)
        nearest_x = max(rect.left, min(x, rect.right))
        nearest_y = max(rect.top, min(y, rect.bottom))
        dx = x - nearest_x
        dy = y - nearest_y
        return dx * dx + dy * dy <= radius * radius
