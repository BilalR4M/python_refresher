import pygame
from ..settings import BOSS_HP, BOSS_SPEED, BOSS_SIZE, BOSS_POINTS


class Boss:
    def __init__(self, game):
        self.game = game
        self.hp = BOSS_HP
        self.max_hp = BOSS_HP
        self.points = BOSS_POINTS
        self.x = 480.0
        self.y = 120.0
        self.vx = BOSS_SPEED
        self.dir = 1
        self.w, self.h = BOSS_SIZE
        self.rect = pygame.Rect(0, 0, self.w, self.h)
        self.rect.center = (int(self.x), int(self.y))
        self.flash = 0.0
        self.image = self._make()

    def _make(self):
        surf = pygame.Surface((self.w, self.h), pygame.SRCALPHA)
        pygame.draw.rect(surf, (120, 0, 160), surf.get_rect(), border_radius=12)
        pygame.draw.circle(surf, (255, 220, 60), (self.w//3, self.h//3), 10)
        pygame.draw.circle(surf, (255, 220, 60), (2*self.w//3, self.h//3), 10)
        return surf

    def update(self, dt, arena):
        self.x += self.vx * self.dir * dt
        if self.rect.right >= arena.right or self.rect.left <= arena.left:
            self.dir *= -1
            self.y += 18
        self.rect.center = (int(self.x), int(self.y))
        self.flash = max(0.0, self.flash - dt)

    def hit(self, dmg=1):
        self.hp -= dmg
        self.flash = 0.15
        return self.hp <= 0

    def draw(self, surf):
        surf.blit(self.image, self.rect)
        ratio = max(0, self.hp / self.max_hp)
        pygame.draw.rect(surf, (80, 0, 0), (self.rect.x, self.rect.y - 12, self.rect.width, 8))
        pygame.draw.rect(surf, (0, 200, 0), (self.rect.x, self.rect.y - 12, int(self.rect.width * ratio), 8))
