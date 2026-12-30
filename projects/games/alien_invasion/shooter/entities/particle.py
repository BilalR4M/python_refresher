import pygame
import random
from ..settings import PARTICLE_LIFE


class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.vx = random.uniform(-120, 120)
        self.vy = random.uniform(-120, 120)
        self.t = PARTICLE_LIFE
        self.color = color

    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vx *= 0.92
        self.vy *= 0.92
        self.t -= dt
        return self.t > 0

    def draw(self, surf):
        a = max(0, self.t / PARTICLE_LIFE)
        r = max(1, int(4 * a))
        pygame.draw.circle(surf, self.color, (int(self.x), int(self.y)), r)


class Popup:
    def __init__(self, x, y, text, color=(255, 255, 255)):
        self.x = x
        self.y = y
        self.text = text
        self.color = color
        self.t = 0.9
        self.vy = -60.0

    def update(self, dt):
        self.y += self.vy * dt
        self.t -= dt
        return self.t > 0

    def draw(self, surf, font):
        a = max(0, self.t / 0.9)
        img = font.render(self.text, True, self.color)
        img.set_alpha(int(255 * a))
        surf.blit(img, img.get_rect(center=(int(self.x), int(self.y))))
