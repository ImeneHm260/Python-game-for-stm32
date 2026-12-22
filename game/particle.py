import math
import random

import pygame

from settings import CYAN, ORANGE, RED, WHITE, YELLOW


PARTICLE_COLORS = (ORANGE, RED, YELLOW, WHITE, CYAN)


class Particle:
    def __init__(self, x: float, y: float) -> None:
        angle = random.uniform(0, math.tau)
        speed = random.uniform(25, 115)
        self.x = x
        self.y = y
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed
        self.life = random.uniform(0.25, 0.65)
        self.max_life = self.life
        self.color = random.choice(PARTICLE_COLORS)
        self.size = random.choice((1, 2, 2, 3))

    def update(self, dt: float) -> None:
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vx *= 0.96
        self.vy *= 0.96
        self.life -= dt

    def draw(self, surface: pygame.Surface) -> None:
        if self.life > 0:
            pygame.draw.rect(
                surface,
                self.color,
                (round(self.x), round(self.y), self.size, self.size),
            )
