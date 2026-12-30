import pygame
from ..settings import LOGICAL_W, HUD_H, BG


class HUD:
    def __init__(self, game):
        self.game = game
        self.font = pygame.font.SysFont('consolas', 22, bold=True)
        self.small = pygame.font.SysFont('consolas', 16)

    def _pill_rects(self, s):
        """Return (rect, kind, remaining) for buff pills, reserved to the right
        of the centered SCORE / WAVE text so they never overlap."""
        pill_right = LOGICAL_W - 12
        pill_left_limit = LOGICAL_W // 2 + 170
        slot_w = 150
        gap = 8
        px = pill_right
        out = []
        for kind, rem in s.buffs.items():
            txt = f"{kind} {rem:0.1f}"
            img = self.small.render(txt, True, (0, 0, 0))
            w = min(img.get_width() + 12, slot_w)
            if px - w < pill_left_limit:
                break
            px -= w
            out.append((pygame.Rect(px, 18, w, 28), kind, rem))
            px -= gap
        return out

    def buff_pill_rects(self):
        return self._pill_rects(self.game.stats)

    def draw(self, surf):
        g = self.game
        s = g.stats
        # strip
        pygame.draw.rect(surf, (12, 16, 28), (0, 0, LOGICAL_W, HUD_H))
        # lives
        x = 12
        for i in range(s.lives):
            pygame.draw.circle(surf, (80, 200, 120), (x + i*20, 32), 7)
        # score
        score_txt = f"SCORE {s.score:06d}"
        img = self.font.render(score_txt, True, (230, 230, 240))
        surf.blit(img, (LOGICAL_W//2 - 120, 22))
        # wave
        wave_txt = f"WAVE {s.wave}"
        img = self.font.render(wave_txt, True, (230, 230, 240))
        surf.blit(img, (LOGICAL_W//2 + 40, 22))
        # buff pills - right-aligned in a reserved column that never overlaps
        # the centered SCORE / WAVE text. Fixed slot width keeps layout stable.
        for rect, kind, rem in self._pill_rects(s):
            col = (100, 220, 255) if not (rem < 1.2) else (255, 120, 120)
            pygame.draw.rect(surf, col, rect, border_radius=6)
            txt = f"{kind} {rem:0.1f}"
            img = self.small.render(txt, True, (0, 0, 0))
            surf.blit(img, (rect.x + 6, 24))
        # bottom hints
        hint = "A/D move  Space fire  Esc pause  R restart  M mute"
        himg = self.small.render(hint, True, (120, 130, 150))
        surf.blit(himg, (12, 692))
