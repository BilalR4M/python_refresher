import pygame
import math
from ..settings import BUFF_CAPSULE_SPEED, BUFF_CAPSULE_LIFE, LOGICAL_H


class BuffCapsule:
    BUFFS = ['RAPID_FIRE', 'SPREAD_SHOT', 'SHIELD', 'PIERCE', 'SCORE_2X']

    def __init__(self, game, x, y, kind):
        self.game = game
        self.kind = kind
        self.x = x
        self.y = y
        self.vy = BUFF_CAPSULE_SPEED
        self.t = BUFF_CAPSULE_LIFE
        self.bob = 0.0
        self.rect = pygame.Rect(0, 0, 26, 26)
        self.rect.center = (int(x), int(y))

    def update(self, dt, arena):
        self.y += self.vy * dt
        self.bob += dt * 4
        self.t -= dt
        self.rect.center = (int(self.x + math.sin(self.bob) * 4), int(self.y))
        return self.t > 0 and self.rect.top < arena.bottom

    def draw(self, surf):
        pygame.draw.circle(surf, (100, 220, 255), self.rect.center, 13)
        font = pygame.font.SysFont(None, 16)
        img = font.render(self.kind[:2], True, (0, 0, 0))
        surf.blit(img, img.get_rect(center=self.rect.center))
