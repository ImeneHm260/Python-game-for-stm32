import pygame

from settings import HEIGHT, WIDTH


class ArcadeTrack:
    def __init__(self) -> None:
        self.marking_phase = 0.0
        self.light_phase = 0.0

    def update(self, dt: float, speed: float = 1.0) -> None:
        self.marking_phase = (self.marking_phase + dt * speed * 92) % 52
        self.light_phase = (self.light_phase + dt * speed * 72) % 40

    def draw(self, surface: pygame.Surface) -> None:
        surface.fill((13, 12, 31))
        pygame.draw.rect(surface, (17, 18, 40), (0, 0, WIDTH, HEIGHT))

        # Parallel dashed dividers keep the course flat and clearly top-down.
        for lane_index in range(1, 4):
            x = WIDTH * lane_index // 4
            for y in range(-52, HEIGHT + 52, 52):
                mark_y = round(y + self.marking_phase)
                pygame.draw.rect(surface, (52, 48, 86), (x - 1, mark_y, 2, 27))

        # Subtle transverse bands make the road feel like it is scrolling under the ball.
        for y in range(-40, HEIGHT + 40, 40):
            band_y = round(y + self.light_phase)
            pygame.draw.line(surface, (20, 22, 46), (0, band_y), (WIDTH, band_y), 1)

        for y in range(-32, HEIGHT + 32, 32):
            light_y = round(y + self.light_phase)
            color = (173, 68, 173) if (y // 32) % 2 == 0 else (46, 192, 189)
            pygame.draw.rect(surface, color, (0, light_y, 5, 16))
            pygame.draw.rect(surface, color, (WIDTH - 5, light_y, 5, 16))

        pygame.draw.line(surface, (104, 49, 138), (6, 0), (6, HEIGHT), 1)
        pygame.draw.line(surface, (38, 155, 159), (WIDTH - 7, 0), (WIDTH - 7, HEIGHT), 1)
