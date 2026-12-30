import sys
import pygame
import time

from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien
from boss import Boss
from muzzle_flash import MuzzleFlash
from game_stats import GameStats
from button import Button
from scoreboard import Scoreboard


class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self):
        """Initialize the game, and create game resources."""
        pygame.init()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")

        self.stats = GameStats(self)
        self.sb = Scoreboard(self)

        self.clock = pygame.time.Clock()
        self.dt = 0.0

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self.boss = None
        self.flashes = pygame.sprite.Group()

        self._create_fleet()

        self.play_button = Button(self, "Play")

        self.level_banner_until = 0
        self.level_banner_text = ""

    def run_game(self):
        try:
            while True:
                self.dt = self.clock.tick(60) / 1000.0
                self._check_events()
                if self.stats.game_active:
                    self.ship.update()
                    self._update_bullets()
                    self._update_aliens()
                    self.flashes.update()
                    if self.boss is not None:
                        self.boss.update()
                self._update_screen()
        finally:
            pygame.quit()

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._check_play_button(pygame.mouse.get_pos())

    def _check_play_button(self, mouse_pos):
        if self.play_button.rect.collidepoint(mouse_pos) and not self.stats.game_active:
            self.settings.initialize_dynamic_settings()
            self.stats.reset_stats()
            self.stats.game_active = True
            self.sb.prep_score()
            self.sb.prep_level()
            self.sb.prep_ships()
            self.aliens.empty()
            self.bullets.empty()
            self.boss = None
            self._create_fleet()
            self.ship.center_ship()
            pygame.mouse.set_visible(False)
            self.level_banner_text = f"Level {self.stats.level}"
            self.level_banner_until = pygame.time.get_ticks() + self.settings.level_banner_duration

    def _check_keydown_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key == pygame.K_q:
            sys.exit()

    def _check_keyup_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _fire_bullet(self):
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)
            self.flashes.add(MuzzleFlash(self, self.ship.rect.midtop))

    def _update_bullets(self):
        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)
        self._check_bullet_collisions()

    def _check_bullet_collisions(self):
        # Aliens
        collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)
        if collisions:
            for aliens in collisions.values():
                for a in aliens:
                    self.stats.score += getattr(a, 'points', self.settings.alien_points)
            self.sb.prep_score()
            self.sb.check_high_score()

        # Boss
        if self.boss is not None:
            boss_hits = pygame.sprite.spritecollide(self.boss, self.bullets, True)
            for _ in boss_hits:
                self.boss.hit()
                self.stats.score += 10
                self.sb.prep_score()
                self.sb.check_high_score()
            if self.boss.hp <= 0:
                self.stats.score += self.settings.boss_points
                self.sb.prep_score()
                self.sb.check_high_score()
                self.boss = None
                self.stats.boss_active = False
                self._advance_level()

        if not self.aliens and self.boss is None:
            if self.stats.level % 5 == 0 and not self.stats.boss_active:
                self.stats.boss_active = True
                self.boss = Boss(self)
            else:
                self._advance_level()

    def _advance_level(self):
        self.bullets.empty()
        self.stats.level += 1
        self.sb.prep_level()
        self.settings.increase_speed()
        self._create_fleet()
        self.level_banner_text = f"Level {self.stats.level}"
        self.level_banner_until = pygame.time.get_ticks() + self.settings.level_banner_duration

    def _update_aliens(self):
        if self.boss is not None:
            # aliens may still exist? clear them for boss fight
            if self.aliens:
                self.aliens.empty()
            return
        self._check_fleet_edges()
        self.aliens.update()
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        self._check_aliens_bottom()

    def _check_aliens_bottom(self):
        screen_rect = self.screen.get_rect()
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= screen_rect.bottom:
                self._ship_hit()
                break

    def _ship_hit(self):
        if self.stats.ships_left > 0:
            self.stats.ships_left -= 1
            self.sb.prep_ships()
            self.aliens.empty()
            self.bullets.empty()
            self.boss = None
            self.stats.boss_active = False
            self._create_fleet()
            self.ship.center_ship()
            pygame.time.delay(500)
        else:
            self.stats.game_active = False
            pygame.mouse.set_visible(True)

    def _create_fleet(self):
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        available_space_x = self.settings.screen_width - (2 * alien_width)
        number_aliens_x = available_space_x // (2 * alien_width)
        ship_height = self.ship.rect.height
        available_space_y = (self.settings.screen_height -
                             (3 * alien_height) - ship_height)
        number_rows = min(len(self.settings.alien_row_types), available_space_y // (2 * alien_height))

        for row_number in range(number_rows):
            atype = self.settings.alien_row_types[row_number % len(self.settings.alien_row_types)]
            for alien_number in range(number_aliens_x):
                self._create_alien(alien_number, row_number, atype)

    def _create_alien(self, alien_number, row_number, alien_type):
        alien = Alien(self, alien_type)
        alien_width, alien_height = alien.rect.size
        alien.x = alien_width + 2 * alien_width * alien_number
        alien.rect.x = alien.x
        alien.rect.y = alien_height + 2 * alien_height * row_number
        self.aliens.add(alien)

    def _check_fleet_edges(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _update_screen(self):
        self.screen.fill(self.settings.bg_color)
        self.ship.blitme()
        self.bullets.draw(self.screen)
        self.aliens.draw(self.screen)
        self.flashes.draw(self.screen)
        if self.boss is not None:
            self.screen.blit(self.boss.image, self.boss.rect)
            self.boss.draw_hp(self.screen)
        self.sb.show_score()

        if not self.stats.game_active:
            self.play_button.draw_button()

        # Level banner
        if self.stats.game_active and pygame.time.get_ticks() < self.level_banner_until:
            font = pygame.font.SysFont(None, 64)
            img = font.render(self.level_banner_text, True, (0, 0, 0))
            rect = img.get_rect(center=self.screen.get_rect().center)
            self.screen.blit(img, rect)

        pygame.display.flip()


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
