import pygame

from game.background import ArcadeTrack
from game.audio import SoundEffects
from game.game_manager import GameManager
from game.ui import ArcadeUI
from hardware.serial_manager import SerialManager, roll_to_axis
from settings import (
    BAUD_RATE,
    FPS,
    HEIGHT,
    INPUT_MODE,
    ROLL_DEAD_ZONE,
    ROLL_MAX_ANGLE,
    ROLL_SENSITIVITY,
    SCALE,
    SERIAL_PORT,
    TITLE,
    WIDTH,
)


def main() -> None:
    if INPUT_MODE not in {"keyboard", "stm32"}:
        raise ValueError('INPUT_MODE must be either "keyboard" or "stm32"')

    pygame.init()
    pygame.display.set_caption(TITLE)
    window = pygame.display.set_mode((WIDTH * SCALE, HEIGHT * SCALE))
    canvas = pygame.Surface((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    track = ArcadeTrack()
    game = GameManager()
    ui = ArcadeUI()
    sounds = SoundEffects()
    serial_manager = None

    if INPUT_MODE == "stm32":
        serial_manager = SerialManager(SERIAL_PORT, BAUD_RATE)
        serial_manager.start()
        serial_manager.send("PING")

    running = True
    try:
        while running:
            dt = min(clock.tick(FPS) / 1000.0, 0.05)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        running = False
                    elif event.key == pygame.K_c and serial_manager is not None:
                        serial_manager.send("CAL")
                    elif event.key in (pygame.K_p, pygame.K_ESCAPE):
                        if game.state in (game.PLAYING, game.PAUSED):
                            game.toggle_pause()
                        elif game.state == game.GAME_OVER and event.key == pygame.K_ESCAPE:
                            game.return_to_menu()
                    elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_r):
                        if game.state in (game.MENU, game.GAME_OVER):
                            game.start()
                            sounds.play_launch()

            keys = pygame.key.get_pressed()
            if INPUT_MODE == "keyboard":
                horizontal_input = float(keys[pygame.K_RIGHT]) - float(keys[pygame.K_LEFT])
            else:
                roll = serial_manager.get_roll() if serial_manager else None
                horizontal_input = roll_to_axis(
                    roll, ROLL_DEAD_ZONE, ROLL_MAX_ANGLE, ROLL_SENSITIVITY
                )

            track.update(dt, 1.0 if game.state == game.PLAYING else 0.35)
            old_lives = game.lives
            previous_state = game.state
            collided = game.update(dt, horizontal_input)
            if collided:
                sounds.play_hit()
            if game.state == game.GAME_OVER and previous_state != game.GAME_OVER:
                sounds.play_game_over()
            if serial_manager is not None and game.lives < old_lives:
                serial_manager.send("LED3=1")
                if game.state == game.GAME_OVER:
                    serial_manager.send("LED6=1")

            track.draw(canvas)
            game.draw_world(canvas)
            input_label = "KEYBOARD" if INPUT_MODE == "keyboard" else "STM32 ROLL"
            ui.draw_hud(canvas, game.score, game.best_score, game.lives, input_label)
            status = serial_manager.status if serial_manager is not None else "KEYBOARD"
            ui.draw_connection(canvas, status, INPUT_MODE)

            if game.state == game.MENU:
                ui.draw_menu(canvas, game.best_score)
            elif game.state == game.PAUSED:
                ui.draw_pause(canvas)
            elif game.state == game.GAME_OVER:
                ui.draw_game_over(canvas, game.score, game.best_score)

            scaled = pygame.transform.scale(canvas, (WIDTH * SCALE, HEIGHT * SCALE))
            window.blit(scaled, (0, 0))
            pygame.display.flip()
    finally:
        game.save_best_score()
        if serial_manager is not None:
            serial_manager.close()
        pygame.quit()


if __name__ == "__main__":
    main()
