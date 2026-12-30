import pygame
from ..settings import FLASH_DURATION


class MuzzleFlash:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.t = FLASH_DURATION

    def update(self, dt):
        self.t -= dt
        return self.t > 0

    def draw(self, surf):
        a = max(0, self.t / FLASH_DURATION)
        r = int(6 + 10 * (1 - a))
        pygame.draw.circle(surf, (255, 220, 80), (int(self.x), int(self.y)), r)
