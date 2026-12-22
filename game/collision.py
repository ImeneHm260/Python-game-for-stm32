from game.ball import Ball
from game.obstacle import Obstacle


def ball_hits_obstacle(ball: Ball, obstacle: Obstacle) -> bool:
    return obstacle.collides_with(ball.x, ball.y, ball.radius)
