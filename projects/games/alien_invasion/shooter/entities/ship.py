import pygame
from ..settings import SHIP_SPEED, SHIP_ACCEL, SHIP_DAMP, LOGICAL_W, LOGICAL_H, SHIP_SAFE_Y, FIRE_INTERVAL
from .bullet import Bullet
from .muzzle_flash import MuzzleFlash


class Ship:
    def __init__(self, game):
        self.game = game
        self.settings = game.settings
        self.image = game.assets['ship']
        self.rect = self.image.get_rect()
        self.fire_cd = 0.0
        self.reset()

    def reset(self):
        self.x = LOGICAL_W / 2
        self.y = int(LOGICAL_H * SHIP_SAFE_Y)
        self.vx = 0.0
        self.fire_cd = 0.0
        self.rect.center = (int(self.x), int(self.y))

    def update(self, dt, keys):
        accel = 0.0
        if keys.get(pygame.K_LEFT, False) or keys.get(pygame.K_a, False):
            accel -= SHIP_ACCEL
        if keys.get(pygame.K_RIGHT, False) or keys.get(pygame.K_d, False):
            accel += SHIP_ACCEL
        self.vx += accel * dt
        self.vx *= (SHIP_DAMP ** (dt * 60))
        self.x += self.vx * dt
        arena = self.game.arena
        half = self.rect.width / 2
        self.x = max(arena.left + half, min(arena.right - half, self.x))
        self.rect.centerx = int(self.x)
        self.rect.centery = int(self.y)

        # fire cooldown ticks down regardless of input state
        if self.fire_cd > 0.0:
            self.fire_cd = max(0.0, self.fire_cd - dt)

    def fire(self):
        if self.fire_cd > 0.0:
            return 0
        rapid = 'RAPID_FIRE' in self.game.stats.buffs
        spread = 'SPREAD_SHOT' in self.game.stats.buffs
        self.fire_cd = (FIRE_INTERVAL * 0.35) if rapid else FIRE_INTERVAL

        bullets = []
        if spread:
            for vx in (-150.0, 0.0, 150.0):
                b = Bullet(self.game, self.rect.centerx, self.rect.top)
                b.vx = vx
                self.game.bullets.append(b)
                bullets.append(b)
        else:
            b = Bullet(self.game, self.rect.centerx, self.rect.top)
            self.game.bullets.append(b)
            bullets.append(b)

        self.game.sfx.play('shoot')
        self.game.flashes.append(MuzzleFlash(self.rect.centerx, self.rect.top))
        return len(bullets)
