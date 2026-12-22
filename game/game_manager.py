import random
from pathlib import Path

from game.ball import Ball
from game.collision import ball_hits_obstacle
from game.obstacle import Obstacle
from game.particle import Particle
from settings import BEST_SCORE_FILE, HEIGHT, WIDTH


class GameManager:
    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    GAME_OVER = "game_over"

    def __init__(self) -> None:
        self.ball = Ball()
        self.obstacles: list[Obstacle] = []
        self.particles: list[Particle] = []
        self.state = self.MENU
        self.score = 0
        self.lives = 3
        self.elapsed = 0.0
        self.spawn_timer = 0.0
        self.best_score = self._load_best_score()

    def start(self) -> None:
        self.ball.reset()
        self.obstacles.clear()
        self.particles.clear()
        self.score = 0
        self.lives = 3
        self.elapsed = 0.0
        self.spawn_timer = 0.45
        self.state = self.PLAYING

    def return_to_menu(self) -> None:
        self.state = self.MENU

    def toggle_pause(self) -> None:
        if self.state == self.PLAYING:
            self.state = self.PAUSED
        elif self.state == self.PAUSED:
            self.state = self.PLAYING

    def update(self, dt: float, horizontal_input: float) -> bool:
        """Advance gameplay; return True when a collision was registered."""
        for particle in self.particles:
            particle.update(dt)
        self.particles = [particle for particle in self.particles if particle.life > 0]

        if self.state != self.PLAYING:
            return False

        dt = min(dt, 0.05)
        self.elapsed += dt
        self.score = int(self.elapsed * 10)
        self.ball.update(dt, horizontal_input)

        spawn_interval = max(0.30, 0.95 - self.elapsed * 0.008)
        self.spawn_timer -= dt
        if self.spawn_timer <= 0:
            self._spawn_obstacle()
            self.spawn_timer = spawn_interval

        for obstacle in self.obstacles:
            obstacle.update(dt)
        self.obstacles = [
            obstacle
            for obstacle in self.obstacles
            if obstacle.y < HEIGHT + obstacle.height
        ]

        if self.ball.invulnerable <= 0:
            for obstacle in self.obstacles:
                if ball_hits_obstacle(self.ball, obstacle):
                    self._explode(self.ball.x, self.ball.y)
                    self.ball.hit()
                    self.lives -= 1
                    if self.lives <= 0:
                        self.state = self.GAME_OVER
                        self.save_best_score()
                    return True
        return False

    def draw_world(self, surface) -> None:
        for obstacle in self.obstacles:
            obstacle.draw(surface)
        for particle in self.particles:
            particle.draw(surface)
        if self.state != self.GAME_OVER:
            self.ball.draw(surface)

    def _spawn_obstacle(self) -> None:
        width = random.randint(18, 42)
        height = random.randint(12, 21)
        x = random.uniform(width / 2 + 5, WIDTH - width / 2 - 5)
        # Keep recently spawned hazards apart to leave a clear route to dodge.
        for _ in range(8):
            if all(
                obstacle.y > 112
                or abs(obstacle.x - x) > (obstacle.width + width) / 2 + 28
                for obstacle in self.obstacles
            ):
                break
            x = random.uniform(width / 2 + 5, WIDTH - width / 2 - 5)
        speed = random.uniform(60, 105) + min(self.elapsed * 1.25, 115)
        self.obstacles.append(Obstacle(x, width, height, speed))

    def _explode(self, x: float, y: float) -> None:
        self.particles.extend(Particle(x, y) for _ in range(24))

    def _load_best_score(self) -> int:
        try:
            return max(0, int(Path(BEST_SCORE_FILE).read_text(encoding="ascii").strip()))
        except FileNotFoundError:
            return 0
        except ValueError as error:
            print(f"Could not read best score: invalid value ({error})")
            return 0
        except OSError as error:
            print(f"Could not read best score: {error}")
            return 0

    def save_best_score(self) -> None:
        if self.score <= self.best_score:
            return
        self.best_score = self.score
        try:
            Path(BEST_SCORE_FILE).write_text(str(self.best_score), encoding="ascii")
        except OSError as error:
            print(f"Could not save best score: {error}")
