import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """A class to represent a single alien in the fleet."""

    def __init__(self, ai_game, alien_type='green'):
        """Initialize the alien and set its starting position."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.alien_type = alien_type

        color, speed_mult, points, size = self.settings.alien_types[alien_type]
        self.color = color
        self.speed_mult = speed_mult
        self.points = points

        # Build a procedural surface
        self.image = pygame.Surface(size, pygame.SRCALPHA)
        pygame.draw.ellipse(self.image, color, self.image.get_rect())
        pygame.draw.rect(self.image, (0, 0, 0), (size[0]//3, size[1]//3, size[0]//3, size[1]//3))
        self.rect = self.image.get_rect()

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.x = float(self.rect.x)

    def check_edges(self):
        """Return True if alien is at edge of screen."""
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)

    def update(self):
        """Move the alien right or left."""
        self.x += (self.settings.alien_speed *
                   self.speed_mult *
                   self.settings.fleet_direction)
        self.rect.x = self.x
