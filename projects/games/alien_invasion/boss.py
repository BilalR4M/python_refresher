import pygame
from pygame.sprite import Sprite


class Boss(Sprite):
    """A boss enemy with multiple hit points."""

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.hp = self.settings.boss_hp
        self.max_hp = self.hp

        size = self.settings.boss_size
        self.image = pygame.Surface(size, pygame.SRCALPHA)
        self._draw(0)
        self.rect = self.image.get_rect()
        self.rect.midtop = self.screen.get_rect().midtop
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
        self.direction = 1
        self.flash_timer = 0

    def _draw(self, flash):
        size = self.settings.boss_size
        self.image.fill((0, 0, 0, 0))
        color = (255, 255, 255) if flash else self.settings.boss_color
        pygame.draw.rect(self.image, color, self.image.get_rect(), border_radius=12)
        # eyes
        pygame.draw.circle(self.image, (255, 255, 0), (size[0]//3, size[1]//3), 8)
        pygame.draw.circle(self.image, (255, 255, 0), (2*size[0]//3, size[1]//3), 8)

    def hit(self):
        self.hp -= 1
        self.flash_timer = 80

    def update(self):
        self.x += self.settings.boss_speed * self.direction
        self.rect.x = self.x
        screen_rect = self.screen.get_rect()
        if self.rect.right >= screen_rect.right or self.rect.left <= 0:
            self.direction *= -1
            self.rect.y += self.settings.boss_drop_speed
            self.y = float(self.rect.y)
        if self.flash_timer > 0:
            self.flash_timer -= 16
        self._draw(1 if self.flash_timer > 40 else 0)

    def draw_hp(self, screen):
        bar_w = self.rect.width
        ratio = max(0, self.hp / self.max_hp)
        pygame.draw.rect(screen, (80, 0, 0), (self.rect.x, self.rect.y - 12, bar_w, 8))
        pygame.draw.rect(screen, (0, 200, 0), (self.rect.x, self.rect.y - 12, int(bar_w * ratio), 8))
