import pygame
from ..settings import LOGICAL_W, LOGICAL_H, BG


class Screens:
    def __init__(self, game):
        self.game = game
        self.font_big = pygame.font.SysFont('consolas', 56, bold=True)
        self.font = pygame.font.SysFont('consolas', 24)
        self.play_rect = pygame.Rect(0, 0, 0, 0)

    def draw_title(self, surf):
        overlay = pygame.Surface((LOGICAL_W, LOGICAL_H), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        surf.blit(overlay, (0, 0))
        t = self.font_big.render("SPACE SHOOTER", True, (230, 230, 240))
        surf.blit(t, t.get_rect(center=(LOGICAL_W//2, 260)))
        p = self.font.render("Click Play or press Space", True, (180, 190, 210))
        surf.blit(p, p.get_rect(center=(LOGICAL_W//2, 340)))
        self._play_button(surf)

    def draw_pause(self, surf):
        overlay = pygame.Surface((LOGICAL_W, LOGICAL_H), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        surf.blit(overlay, (0, 0))
        t = self.font_big.render("PAUSED", True, (230, 230, 240))
        surf.blit(t, t.get_rect(center=(LOGICAL_W//2, 320)))
        p = self.font.render("Esc to resume", True, (180, 190, 210))
        surf.blit(p, p.get_rect(center=(LOGICAL_W//2, 380)))

    def draw_game_over(self, surf):
        overlay = pygame.Surface((LOGICAL_W, LOGICAL_H), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        surf.blit(overlay, (0, 0))
        t = self.font_big.render("GAME OVER", True, (240, 120, 120))
        surf.blit(t, t.get_rect(center=(LOGICAL_W//2, 260)))
        s = self.game.stats
        p = self.font.render(f"Score {s.score}  High {s.high_score}", True, (230, 230, 240))
        surf.blit(p, p.get_rect(center=(LOGICAL_W//2, 340)))
        r = self.font.render("R to restart", True, (180, 190, 210))
        surf.blit(r, r.get_rect(center=(LOGICAL_W//2, 400)))

    def _play_button(self, surf):
        rect = pygame.Rect(LOGICAL_W//2 - 80, 380, 160, 48)
        pygame.draw.rect(surf, (40, 120, 80), rect, border_radius=8)
        t = self.font.render("PLAY", True, (255, 255, 255))
        surf.blit(t, t.get_rect(center=rect.center))
        self.play_rect = rect
