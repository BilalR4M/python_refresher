import pygame
from ..settings import SHIP_SPEED, SHIP_ACCEL, SHIP_DAMP, LOGICAL_W, LOGICAL_H, SHIP_SAFE_Y
from .bullet import Bullet
from .muzzle_flash import MuzzleFlash


class Ship:
    def __init__(self, game):
        self.game = game
        self.settings = game.settings
        self.image = game.assets['ship']
        self.rect = self.image.get_rect()
        self.reset()

    def reset(self):
        self.x = LOGICAL_W / 2
        self.y = int(LOGICAL_H * SHIP_SAFE_Y)
        self.vx = 0.0
        self.rect.center = (int(self.x), int(self.y))

    def update(self, dt, keys):
        accel = 0.0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            accel -= SHIP_ACCEL
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            accel += SHIP_ACCEL
        self.vx += accel * dt
        self.vx *= (SHIP_DAMP ** (dt * 60))
        self.x += self.vx * dt
        half = self.rect.width / 2
        self.x = max(half, min(LOGICAL_W - half, self.x))
        self.rect.centerx = int(self.x)
        self.rect.centery = int(self.y)

    def fire(self):
        b = Bullet(self.game, self.rect.centerx, self.rect.top)
        self.game.bullets.append(b)
        self.game.sfx.play('shoot')
        self.game.flashes.append(MuzzleFlash(self.rect.centerx, self.rect.top))
