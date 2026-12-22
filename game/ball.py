import math

import pygame

from settings import CYAN, HEIGHT, MAGENTA, PURPLE, WHITE, WIDTH


class Ball:
    def __init__(self) -> None:
        self.x = WIDTH / 2
        self.y = HEIGHT - 34
        self.velocity_x = 0.0
        self.radius = 9
        self.invulnerable = 0.0
        self.engine_phase = 0.0

    def reset(self) -> None:
        self.x = WIDTH / 2
        self.velocity_x = 0.0
        self.invulnerable = 0.0

    def update(self, dt: float, horizontal_input: float) -> None:
        self.engine_phase += dt * 18
        if self.invulnerable > 0:
            self.invulnerable = max(0.0, self.invulnerable - dt)

        desired_speed = max(-205.0, min(205.0, horizontal_input * 205.0))
        difference = desired_speed - self.velocity_x
        acceleration = 900.0 * dt
        self.velocity_x += max(-acceleration, min(acceleration, difference))
        self.x = max(15.0, min(WIDTH - 15.0, self.x + self.velocity_x * dt))

    def hit(self) -> None:
        self.invulnerable = 1.25

    def draw(self, surface: pygame.Surface) -> None:
        if self.invulnerable > 0 and int(self.invulnerable * 12) % 2 == 0:
            return

        x, y = round(self.x), round(self.y)
        pulse = math.sin(self.engine_phase) * 1.5
        pygame.draw.circle(surface, (39, 38, 91), (x, y), round(self.radius + 5 + pulse))
        pygame.draw.circle(surface, PURPLE, (x, y), round(self.radius + 3 + pulse))
        pygame.draw.circle(surface, MAGENTA, (x, y), round(self.radius + 1 + pulse))
        pygame.draw.circle(surface, CYAN, (x, y), self.radius)
        pygame.draw.circle(surface, WHITE, (x - 2, y - 3), 3)
