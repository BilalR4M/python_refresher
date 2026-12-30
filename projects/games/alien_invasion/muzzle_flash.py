import pygame
from pygame.sprite import Sprite


class MuzzleFlash(Sprite):
    def __init__(self, ai_game, pos):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.image = pygame.Surface((16, 24), pygame.SRCALPHA)
        pygame.draw.polygon(self.image, (255, 220, 80), [(8, 0), (16, 24), (8, 18), (0, 24)])
        self.rect = self.image.get_rect()
        self.rect.midbottom = pos
        self.timer = self.settings.flash_duration

    def update(self):
        self.timer -= 16
        if self.timer <= 0:
            self.kill()
