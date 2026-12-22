import unittest

from game.game_manager import GameManager
from game.obstacle import Obstacle
from settings import HEIGHT, WIDTH


class GameplayTests(unittest.TestCase):
    def test_ball_moves_horizontally_with_fixed_vertical_position_and_bounds(self) -> None:
        game = GameManager()
        game.start()
        fixed_y = game.ball.y

        for _ in range(100):
            game.update(0.05, 1.0)
        self.assertEqual(game.ball.y, fixed_y)
        self.assertLessEqual(game.ball.x, WIDTH - 15)

        for _ in range(100):
            game.update(0.05, -1.0)
        self.assertEqual(game.ball.y, fixed_y)
        self.assertGreaterEqual(game.ball.x, 15)
        self.assertEqual(fixed_y, HEIGHT - 34)

    def test_collision_removes_one_life_and_invulnerability_blocks_repeat_hits(self) -> None:
        game = GameManager()
        game.start()
        obstacle = Obstacle(game.ball.x, width=20, height=20, speed=0)
        obstacle.y = game.ball.y
        game.obstacles.append(obstacle)

        self.assertTrue(game.update(1 / 60, 0.0))
        self.assertEqual(game.lives, 2)
        self.assertFalse(game.update(1 / 60, 0.0))
        self.assertEqual(game.lives, 2)


if __name__ == "__main__":
    unittest.main()
