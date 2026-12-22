from array import array
import math

import pygame


class SoundEffects:
    def __init__(self) -> None:
        self.launch = None
        self.hit = None
        self.game_over = None
        try:
            if pygame.mixer.get_init() is None:
                pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=256)
            self.launch = self._tone(190, 620, 0.16)
            self.hit = self._tone(520, 75, 0.32)
            self.game_over = self._tone(260, 55, 0.55)
        except pygame.error as error:
            print(f"Audio unavailable: {error}")

    @staticmethod
    def _tone(start_hz: float, end_hz: float, duration: float) -> pygame.mixer.Sound:
        sample_rate = 22050
        sample_count = int(sample_rate * duration)
        samples = array("h")
        phase = 0.0
        for index in range(sample_count):
            progress = index / sample_count
            frequency = start_hz + (end_hz - start_hz) * progress
            phase += math.tau * frequency / sample_rate
            envelope = (1.0 - progress) ** 2
            samples.append(int(math.sin(phase) * 21000 * envelope))
        return pygame.mixer.Sound(buffer=samples.tobytes())

    @staticmethod
    def _play(sound) -> None:
        if sound is not None:
            sound.play()

    def play_launch(self) -> None:
        self._play(self.launch)

    def play_hit(self) -> None:
        self._play(self.hit)

    def play_game_over(self) -> None:
        self._play(self.game_over)
