import pygame
import math
from ..settings import COMMANDER_SPEED, COMMANDER_MIN_Y_PCT, COMMANDER_MAX_Y_PCT, LOGICAL_H, COMMANDER_HP, COMMANDER_POINTS


class Commander:
    STATES = ('PATROL_Y', 'STRAFE_WAVE', 'DESCEND_CLAMP', 'RECOVER')

    def __init__(self, game):
        self.game = game
        self.hp = COMMANDER_HP
        self.max_hp = COMMANDER_HP
        self.points = COMMANDER_POINTS
        self.state = 'PATROL_Y'
        self.state_timer = 0.0
        self.x = 120.0
        self.y = LOGICAL_H * 0.25
        self.vx = 0.0
        self.vy = COMMANDER_SPEED
        self.min_y = LOGICAL_H * COMMANDER_MIN_Y_PCT
        self.max_y = LOGICAL_H * COMMANDER_MAX_Y_PCT
        self.telegraph = 0.0
        self.fire_cd = 1.0
        self.w = 60
        self.h = 44
        self.rect = pygame.Rect(0, 0, self.w, self.h)
        self.dir = 1
        self.image = self._make()

    def _make(self):
        surf = pygame.Surface((self.w, self.h), pygame.SRCALPHA)
        pygame.draw.ellipse(surf, (120, 0, 160), surf.get_rect())
        pygame.draw.circle(surf, (255, 200, 60), (self.w//2, self.h//2), 8)
        return surf

    def update(self, dt, arena):
        self.state_timer += dt
        if self.state == 'PATROL_Y':
            self.vy = COMMANDER_SPEED * self.dir
            if self.y <= self.min_y:
                self.y = self.min_y
                self.dir = 1
                self.state = 'STRAFE_WAVE'
                self.state_timer = 0.0
            elif self.y >= self.max_y:
                self.y = self.max_y
                self.dir = -1
                self.state = 'STRAFE_WAVE'
                self.state_timer = 0.0
        elif self.state == 'STRAFE_WAVE':
            self.vx = 140.0 * math.sin(self.state_timer * 3.0)
            self.vy = 0.0
            if self.state_timer > 1.2:
                self.state = 'DESCEND_CLAMP'
                self.state_timer = 0.0
        elif self.state == 'DESCEND_CLAMP':
            self.vy = COMMANDER_SPEED * 0.6
            self.vx *= 0.9
            if self.y >= self.max_y:
                self.y = self.max_y
                self.state = 'RECOVER'
                self.state_timer = 0.0
        elif self.state == 'RECOVER':
            self.vy = -COMMANDER_SPEED * 0.8
            self.vx = 0.0
            if self.y <= self.min_y + 20:
                self.state = 'PATROL_Y'
                self.state_timer = 0.0
                self.dir = 1

        self.x += self.vx * dt
        self.y += self.vy * dt
        self.x = max(self.w/2, min(arena.right - self.w/2, self.x))
        self.y = max(self.min_y, min(self.max_y, self.y))
        self.rect.center = (int(self.x), int(self.y))

        self.fire_cd -= dt
        self.telegraph = max(0.0, self.telegraph - dt)
        if self.fire_cd <= 0.4 and self.telegraph == 0:
            self.telegraph = 0.4
        if self.fire_cd <= 0:
            self.fire_cd = 1.6
            self.telegraph = 0.0
            self.game.enemy_bullets.append(EnemyBullet(self.game, self.rect.centerx, self.rect.bottom))

    def hit(self, dmg=1):
        self.hp -= dmg
        return self.hp <= 0

    def draw(self, surf):
        surf.blit(self.image, self.rect)
        if self.telegraph > 0:
            a = int(200 * (self.telegraph / 0.4))
            s = pygame.Surface((self.rect.width + 12, self.rect.height + 12), pygame.SRCALPHA)
            pygame.draw.ellipse(s, (255, 80, 80, a), s.get_rect(), 2)
            surf.blit(s, (self.rect.x - 6, self.rect.y - 6))
        # hp bar
        ratio = max(0, self.hp / self.max_hp)
        pygame.draw.rect(surf, (80, 0, 0), (self.rect.x, self.rect.y - 10, self.rect.width, 6))
        pygame.draw.rect(surf, (0, 200, 0), (self.rect.x, self.rect.y - 10, int(self.rect.width * ratio), 6))


class EnemyBullet:
    def __init__(self, game, x, y):
        self.game = game
        self.x = x
        self.y = y
        self.vy = 260.0
        self.rect = pygame.Rect(0, 0, 6, 12)
        self.rect.center = (int(x), int(y))

    def update(self, dt):
        self.y += self.vy * dt
        self.rect.center = (int(self.x), int(self.y))

    def offscreen(self, arena):
        return self.rect.top > arena.bottom
