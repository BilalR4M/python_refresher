import os
import pygame
import random
from .settings import *
from .stats import GameStats
from .core.geometry import letterbox
from .entities.ship import Ship
from .entities.bullet import Bullet
from .entities.alien import Alien
from .entities.commander import Commander
from .entities.boss import Boss
from .entities.buff import BuffCapsule
from .entities.particle import Particle, Popup
from .simulation.formation import Formation
from .simulation.buff_director import BuffDirector
from .ui.hud import HUD
from .ui.screens import Screens
from .audio.sfx import SFX


class GameState:
    TITLE = 0
    PLAYING = 1
    PAUSED = 2
    GAME_OVER = 3


class Game:
    def __init__(self):
        pygame.init()
        try:
            pygame.mixer.init()
        except Exception:
            pass
        import shooter.settings as S
        self.settings = S
        self.S = S
        self.screen = pygame.display.set_mode((LOGICAL_W, LOGICAL_H), pygame.RESIZABLE)
        pygame.display.set_caption("Space Shooter")
        self.clock = pygame.time.Clock()
        self.key_state = {}
        self.dt = 0.0
        self.state = GameState.TITLE

        # assets
        ship_path = os.path.join(os.path.dirname(__file__), '..', 'assets', 'ship', 'space_ship_v1.png')
        try:
            ship_img = pygame.image.load(ship_path).convert_alpha()
        except Exception:
            # graceful fallback: a colored ship silhouette so the game still boots
            ship_img = pygame.Surface((36, 28), pygame.SRCALPHA)
            pygame.draw.ellipse(ship_img, (80, 200, 120), ship_img.get_rect())
        self.assets = {'ship': ship_img}

        self.stats = GameStats()
        self.sfx = SFX()
        self.arena = pygame.Rect(*ARENA_RECT)
        self.stars = self._make_stars()

        self.ship = Ship(self)
        self.bullets = []
        self.enemy_bullets = []
        self.formation = Formation(self)
        self.commander = None
        self.boss = None
        self.buffs_list = []
        self.buff_director = BuffDirector(self)
        self.particles = []
        self.popups = []
        self.flashes = []
        self.hud = HUD(self)
        self.screens = Screens(self)
        self.font_small = pygame.font.SysFont('consolas', 18)

        self._start_wave()

    def _make_stars(self):
        layers = []
        for count, speed in ((60, 20), (40, 45), (25, 90)):
            stars = []
            for _ in range(count):
                stars.append([random.randrange(LOGICAL_W), random.randrange(LOGICAL_H), speed])
            layers.append(stars)
        return layers

    def _start_wave(self):
        self.formation.build(self.stats.wave)
        self.commander = Commander(self) if self.stats.wave >= 2 else None
        if self.stats.wave % BOSS_EVERY == 0:
            self.boss = Boss(self)
            if self.stats.wave == BOSS_EVERY:
                self.formation.aliens = []
            else:
                # reduced fleet
                self.formation.aliens = self.formation.aliens[:len(self.formation.aliens)//2]
        else:
            self.boss = None
        self.buff_director.reset()
        self.bullets = []
        self.enemy_bullets = []
        self.buffs_list = []
        self.particles = []
        self.popups = []
        self.flashes = []
        self.ship.reset()

    def make_alien(self, kind, x, y):
        return Alien(self, kind, x, y)

    def run(self):
        try:
            while True:
                self.dt = min(self.clock.tick(60) / 1000.0, MAX_DT)
                self._events()
                if self.state == GameState.PLAYING:
                    self._update()
                self._draw()
        finally:
            pygame.quit()

    def _events(self):
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                raise SystemExit
            if e.type == pygame.KEYDOWN:
                self.key_state[e.key] = True
                if e.key == pygame.K_ESCAPE:
                    if self.state == GameState.PLAYING:
                        self.state = GameState.PAUSED
                    elif self.state == GameState.PAUSED:
                        self.state = GameState.PLAYING
                if e.key == pygame.K_SPACE:
                    if self.state == GameState.TITLE:
                        self.state = GameState.PLAYING
                    elif self.state == GameState.PLAYING:
                        self.ship.fire()
                if e.key == pygame.K_r:
                    if self.state in (GameState.GAME_OVER, GameState.PAUSED):
                        self.stats.reset_run()
                        self._start_wave()
                        self.state = GameState.PLAYING
                if e.key == pygame.K_m:
                    self.sfx.toggle_mute()
            if e.type == pygame.KEYUP:
                self.key_state[e.key] = False
            if e.type == pygame.WINDOWFOCUSLOST:
                # clear keys so no stuck movement when the window loses focus
                self.key_state.clear()
            if e.type == pygame.MOUSEBUTTONDOWN and self.state == GameState.TITLE:
                vp, scale = letterbox(self.screen, LOGICAL_W, LOGICAL_H)
                mx, my = e.pos
                lx = (mx - vp.x) / scale
                ly = (my - vp.y) / scale
                if self.screens.play_rect.collidepoint(lx, ly):
                    self.state = GameState.PLAYING

    def _update(self):
        # Continuous movement: authoritative per-frame keyboard state OR-ed with
        # the event-based key_state so real keyboards and injected test state both work.
        pressed = pygame.key.get_pressed()
        keys = {
            pygame.K_LEFT: self.key_state.get(pygame.K_LEFT, False) or bool(pressed[pygame.K_LEFT]),
            pygame.K_RIGHT: self.key_state.get(pygame.K_RIGHT, False) or bool(pressed[pygame.K_RIGHT]),
            pygame.K_a: self.key_state.get(pygame.K_a, False) or bool(pressed[pygame.K_a]),
            pygame.K_d: self.key_state.get(pygame.K_d, False) or bool(pressed[pygame.K_d]),
        }
        self.ship.update(self.dt, keys)

        # bullets
        for b in self.bullets:
            b.update(self.dt)
        self.bullets = [b for b in self.bullets if not b.offscreen(self.arena)]

        for eb in self.enemy_bullets:
            eb.update(self.dt)
        self.enemy_bullets = [eb for eb in self.enemy_bullets if not eb.offscreen(self.arena)]

        # formation
        self.formation.update(self.dt, self.arena)
        self.formation.prune()
        if self.commander:
            self.commander.update(self.dt, self.arena)
        if self.boss:
            self.boss.update(self.dt, self.arena)

        # flashes
        self.flashes = [f for f in self.flashes if f.update(self.dt)]
        # particles
        self.particles = [p for p in self.particles if p.update(self.dt)]
        # popups
        self.popups = [p for p in self.popups if p.update(self.dt)]
        # buffs
        self.buff_director.update(self.dt)
        # collect buffs
        for c in list(self.buffs_list):
            if self.ship.rect.colliderect(c.rect):
                self.buff_director.collect(c)

        # collisions bullets vs aliens
        for b in list(self.bullets):
            consumed_by_alien = False
            for a in list(self.formation.aliens):
                if self._aabb(b.rect, a.rect):
                    if a.hit():
                        self.stats.add_score(a.points * (2 if 'SCORE_2X' in self.stats.buffs else 1))
                        self.buff_director.on_kill()
                        self._burst(a.rect.center, a.color)
                        self.popups.append(Popup(a.rect.centerx, a.rect.centery, str(a.points), (255, 220, 80)))
                        self.sfx.play('hit')
                    if not b.pierce:
                        if b in self.bullets:
                            self.bullets.remove(b)
                        consumed_by_alien = True
                        break
            # a non-pierce bullet spent on an alien cannot also hit commander/boss
            if consumed_by_alien:
                continue
            # commander
            if self.commander and self.commander.hp > 0 and self._aabb(b.rect, self.commander.rect):
                if self.commander.hit():
                    self.stats.add_score(self.commander.points * (2 if 'SCORE_2X' in self.stats.buffs else 1))
                    self.buff_director.on_kill()
                    self._burst(self.commander.rect.center, (120, 0, 160))
                    self.commander = None
                if not b.pierce:
                    if b in self.bullets:
                        self.bullets.remove(b)
            # boss
            if self.boss and self.boss.hp > 0 and self._aabb(b.rect, self.boss.rect):
                if self.boss.hit():
                    self.stats.add_score(self.boss.points * (2 if 'SCORE_2X' in self.stats.buffs else 1))
                    self.buff_director.on_kill()
                    self._burst(self.boss.rect.center, (120, 0, 160))
                    self.boss = None
                if not b.pierce:
                    if b in self.bullets:
                        self.bullets.remove(b)

        # enemy bullets vs ship: one collision per frame, no stale-snapshot remove crash.
        ship_hit_damaging = False
        for eb in list(self.enemy_bullets):
            if not self.ship.rect.colliderect(eb.rect):
                continue
            if 'SHIELD' in self.stats.buffs:
                del self.stats.buffs['SHIELD']
                if eb in self.enemy_bullets:
                    self.enemy_bullets.remove(eb)
                self._burst(self.ship.rect.center, (100, 220, 255))
                break
            self._ship_hit()
            ship_hit_damaging = True
            if eb in self.enemy_bullets:
                self.enemy_bullets.remove(eb)
            break

        # only resolve one more source if nothing collided yet
        if not ship_hit_damaging:
            for a in self.formation.aliens:
                if self.ship.rect.colliderect(a.rect):
                    self._ship_hit()
                    ship_hit_damaging = True
                    break
        if not ship_hit_damaging and self.commander and self.commander.rect.colliderect(self.ship.rect):
            self._ship_hit()
            ship_hit_damaging = True
        if not ship_hit_damaging and self.boss and self.boss.rect.colliderect(self.ship.rect):
            self._ship_hit()
            ship_hit_damaging = True

        # wave clear (skip on the same frame as a damaging hit so the ship is
        # not immediately respawned into a new wave)
        if (not ship_hit_damaging and not self.formation.aliens
                and self.commander is None and self.boss is None):
            self.stats.wave += 1
            self._start_wave()
            self.sfx.play('level')
            self.popups.append(Popup(LOGICAL_W//2, LOGICAL_H//2, f"WAVE {self.stats.wave}", (120, 220, 255)))

    def _aabb(self, r1, r2):
        return r1.colliderect(r2)

    def _burst(self, pos, color):
        for _ in range(12):
            self.particles.append(Particle(pos[0], pos[1], color))

    def _ship_hit(self):
        self.stats.lives -= 1
        self.sfx.play('explosion')
        self._burst(self.ship.rect.center, (255, 120, 80))
        if self.stats.lives <= 0:
            self.state = GameState.GAME_OVER
        else:
            self.ship.reset()
            self.bullets = []
            self.enemy_bullets = []

    def _draw(self):
        vp, scale = letterbox(self.screen, LOGICAL_W, LOGICAL_H)
        canvas = pygame.Surface((LOGICAL_W, LOGICAL_H))
        # background
        canvas.fill(BG)
        for layer in self.stars:
            for st in layer:
                st[1] += st[2] * self.dt
                if st[1] > LOGICAL_H:
                    st[1] = 0
                    st[0] = random.randrange(LOGICAL_W)
                pygame.draw.circle(canvas, (200, 210, 230), (st[0], int(st[1])), 1)
        # arena
        pygame.draw.rect(canvas, (12, 16, 28), self.arena)
        pygame.draw.rect(canvas, (40, 50, 70), self.arena, 1)
        # entities
        for b in self.bullets:
            pygame.draw.rect(canvas, (240, 240, 255), b.rect)
        for eb in self.enemy_bullets:
            pygame.draw.rect(canvas, (255, 120, 120), eb.rect)
        for a in self.formation.aliens:
            canvas.blit(a.image, a.rect)
        if self.commander:
            self.commander.draw(canvas)
        if self.boss:
            self.boss.draw(canvas)
        for c in self.buffs_list:
            c.draw(canvas)
        for f in self.flashes:
            f.draw(canvas)
        for p in self.particles:
            p.draw(canvas)
        for pop in self.popups:
            pop.draw(canvas, self.font_small)
        self.ship.rect.center = (int(self.ship.x), int(self.ship.y))
        canvas.blit(self.assets['ship'], self.ship.rect)
        # hud
        self.hud.draw(canvas)
        # state overlays
        if self.state == GameState.TITLE:
            self.screens.draw_title(canvas)
        elif self.state == GameState.PAUSED:
            self.screens.draw_pause(canvas)
        elif self.state == GameState.GAME_OVER:
            self.screens.draw_game_over(canvas)
        # blit scaled
        scaled = pygame.transform.scale(canvas, (vp.width, vp.height))
        self.screen.fill((0, 0, 0))
        self.screen.blit(scaled, (vp.x, vp.y))
        pygame.display.flip()
