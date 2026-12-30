import pygame
from ..settings import BULLET_SPEED, BULLET_W, BULLET_H


class Bullet:
    def __init__(self, game, x, y):
        self.game = game
        self.x = x
        self.y = y
        self.vx = 0.0
        self.vy = -BULLET_SPEED
        self.rect = pygame.Rect(0, 0, BULLET_W, BULLET_H)
        self.rect.center = (int(x), int(y))
        self.pierce = 'PIERCE' in game.stats.buffs
        self.hit_ids = set()

    def update(self, dt):
        self.y += self.vy * dt
        self.rect.center = (int(self.x), int(self.y))

    def offscreen(self, arena):
        return self.rect.bottom < arena.top or self.rect.top > arena.bottom or self.rect.right < arena.left or self.rect.left > arena.right
