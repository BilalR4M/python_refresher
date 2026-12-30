import pygame
from ..settings import ALIEN_TIERS


class Alien:
    def __init__(self, game, kind, x, y):
        self.game = game
        self.kind = kind
        color, speed_mult, points, hp = ALIEN_TIERS[kind]
        self.color = color
        self.speed_mult = speed_mult
        self.points = points
        self.hp = hp
        self.max_hp = hp
        self.x = x
        self.y = y
        self.vx = 0.0
        self.vy = 0.0
        self.w = 36
        self.h = 28
        self.rect = pygame.Rect(0, 0, self.w, self.h)
        self.rect.center = (int(x), int(y))
        self.image = self._make_image()

    def _make_image(self):
        surf = pygame.Surface((self.w, self.h), pygame.SRCALPHA)
        pygame.draw.ellipse(surf, self.color, surf.get_rect())
        core = tuple(min(255, c + 60) for c in self.color)
        pygame.draw.ellipse(surf, core, (self.w//4, self.h//4, self.w//2, self.h//2))
        return surf

    def update(self, dt, dx, dy):
        self.x += dx * dt
        self.y += dy * dt
        self.rect.center = (int(self.x), int(self.y))

    def hit(self, dmg=1):
        self.hp -= dmg
        return self.hp <= 0
