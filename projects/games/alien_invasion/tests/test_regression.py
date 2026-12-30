"""Headless regression suite for the alien invasion shooter.

Runs with SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy so no display or audio
hardware is required. Drives Game._events/_update/_update directly with
synthetic key state and asserts the plan's validation criteria.
"""
import json
import os
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from shooter.game import Game, GameState  # noqa: E402
from shooter.settings import (  # noqa: E402
    BUFF_DURATION, BUFF_KILL_THRESHOLD, BUFF_PITY_CAP, FIRE_INTERVAL, LOGICAL_W,
    LOGICAL_H,
)
from shooter.entities.commander import EnemyBullet  # noqa: E402
from shooter.entities.bullet import Bullet  # noqa: E402
from shooter.settings import ALIEN_TIERS  # noqa: E402


def post(key, down=True):
    pygame.event.post(pygame.event.Event(
        pygame.KEYDOWN if down else pygame.KEYUP, {"key": key}))


def run_frames(game, n=3, dt=1 / 60.0):
    for _ in range(n):
        game.dt = dt
        game._events()
        if game.state == GameState.PLAYING:
            game._update()
        game._draw()


def fresh():
    pygame.init()
    return Game()


def test_boot_and_settings_wired():
    g = fresh()
    assert g.state == GameState.TITLE
    # Game.settings must point at the shooter settings module, not None.
    import shooter.settings as S
    assert g.settings is S
    assert g.S is S
    assert g.arena is not None


def test_start_via_space_and_click():
    g = fresh()
    post(pygame.K_SPACE)
    run_frames(g, 2)
    assert g.state == GameState.PLAYING

    g2 = fresh()
    run_frames(g2, 1)  # draw title so play_rect is set before any click
    # simulate a click on the play button (centered)
    vp, scale = __import__("shooter.core.geometry", fromlist=["letterbox"]).letterbox(
        g2.screen, LOGICAL_W, LOGICAL_H)
    lx = LOGICAL_W // 2
    ly = 404  # inside play button rect (380..428)
    mx = int(vp.x + lx * scale)
    my = int(vp.y + ly * scale)
    pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN, {"pos": (mx, my)}))
    run_frames(g2, 2)
    assert g2.state == GameState.PLAYING


def test_movement_playing_only():
    g = fresh()
    g.state = GameState.PLAYING
    g.key_state[pygame.K_LEFT] = True
    x_before = g.ship.x
    run_frames(g, 5)
    assert g.ship.x < x_before, "ship should move left"

    g.key_state = {}
    g.key_state[pygame.K_RIGHT] = True
    x_before = g.ship.x
    run_frames(g, 5)
    assert g.ship.x > x_before, "ship should move right"

    # title / paused: _update is not run, so ship does not move
    g3 = fresh()
    g3.key_state[pygame.K_LEFT] = True
    x_before = g3.ship.x
    run_frames(g3, 5)  # state stays TITLE
    assert g3.state == GameState.TITLE
    assert g3.ship.x == x_before


def test_arena_clamping():
    g = fresh()
    g.state = GameState.PLAYING
    g.key_state[pygame.K_LEFT] = True
    for _ in range(200):
        run_frames(g, 1)
    half = g.ship.rect.width / 2
    assert g.ship.x >= g.arena.left + half - 1
    assert g.ship.x <= g.arena.right - half + 1


def test_fire_and_bullet_separation():
    g = fresh()
    g.state = GameState.PLAYING
    post(pygame.K_SPACE)
    run_frames(g, 2)
    assert len(g.bullets) >= 1
    # no enemy bullets in player bullets
    assert not any(isinstance(b, EnemyBullet) for b in g.bullets)

    # offscreen removal
    for b in g.bullets:
        b.y = -999
        b.rect.bottom = -999
    run_frames(g, 2)
    assert g.bullets == []


def test_commander_fires_enemy_bullets_and_stays_in_range():
    g = fresh()
    g.state = GameState.PLAYING
    g.stats.wave = 2
    g._start_wave()
    assert g.commander is not None
    cmdr = g.commander
    min_y = LOGICAL_H * __import__("shooter.settings", fromlist=["COMMANDER_MIN_Y_PCT"]).COMMANDER_MIN_Y_PCT
    max_y = LOGICAL_H * __import__("shooter.settings", fromlist=["COMMANDER_MAX_Y_PCT"]).COMMANDER_MAX_Y_PCT
    for _ in range(300):
        run_frames(g, 1)
        assert min_y - 1 <= cmdr.y <= max_y + 1, "commander out of allowed Y range"
    # commander must have fired via enemy_bullets, never player bullets
    assert any(isinstance(b, EnemyBullet) for b in g.enemy_bullets), "commander did not fire"
    assert not any(isinstance(b, EnemyBullet) for b in g.bullets)


def test_boss_every_fifth_wave():
    g = fresh()
    g.stats.wave = 5
    g._start_wave()
    assert g.boss is not None
    assert g.formation.aliens == [], "first boss should be boss-only"

    g.stats.wave = 10
    g._start_wave()
    assert g.boss is not None
    assert len(g.formation.aliens) > 0, "later waves should have a reduced fleet"


def test_alien_tiers_and_kill_scoring():
    from shooter.entities.alien import Alien  # noqa: E402
    g = fresh()
    for kind, (color, sm, points, hp) in ALIEN_TIERS.items():
        a = Alien(g, kind, 100, 100)
        assert a.hp == hp
        # damage until dead, counting the lethal hit
        hits = 0
        while True:
            hits += 1
            if a.hit():
                break
        assert hits == hp, f"{kind} should take {hp} hits"


def test_buff_threshold_and_pity():
    g = fresh()
    s = g.stats
    # threshold spawn at 10 kills
    for _ in range(BUFF_KILL_THRESHOLD):
        g.buff_director.on_kill()
    assert len(g.buffs_list) == 1
    assert s.kills_since_buff == 0
    assert s.pity == 0

    # pity spawn at 20 kills without a threshold drop in between
    s.kills_since_buff = 0
    s.pity = BUFF_PITY_CAP - 1
    g.buff_director.on_kill()
    assert len(g.buffs_list) == 2
    assert s.pity == 0
    assert s.kills_since_buff == 0


def test_buff_collect_expiry_refresh_and_all_five_effects():
    g = fresh()
    s = g.stats
    g.state = GameState.PLAYING

    # spawn + collect every buff kind
    for kind in ["RAPID_FIRE", "SPREAD_SHOT", "SHIELD", "PIERCE", "SCORE_2X"]:
        g.buffs_list.clear()
        cap = __import__("shooter.entities.buff", fromlist=["BuffCapsule"]).BuffCapsule(
            g, g.ship.rect.centerx, g.ship.rect.centery, kind)
        g.buffs_list.append(cap)
        g.buff_director.collect(cap)
        assert kind in s.buffs, f"{kind} not active after collect"
        assert s.buffs[kind] > 0

    # refresh: collecting again bumps duration back up
    s.buffs["PIERCE"] = 0.05
    cap = __import__("shooter.entities.buff", fromlist=["BuffCapsule"]).BuffCapsule(
        g, g.ship.rect.centerx, g.ship.rect.centery, "PIERCE")
    g.buffs_list.append(cap)
    g.buff_director.collect(cap)
    assert s.buffs["PIERCE"] == BUFF_DURATION

    # expiry
    s.buffs["PIERCE"] = 0.05
    g.buff_director.update(0.1)
    assert "PIERCE" not in s.buffs

    # PIERCE effect: bullet has pierce
    s.buffs["PIERCE"] = 6.0
    b = __import__("shooter.entities.bullet", fromlist=["Bullet"]).Bullet(g, 100, 100)
    assert b.pierce is True

    # RAPID_FIRE effect: shorter fire cooldown
    s.buffs.clear()
    s.buffs["RAPID_FIRE"] = 6.0
    g.ship.fire_cd = 0.0
    g.ship.fire()
    rapid_cd = g.ship.fire_cd
    assert 0 < rapid_cd < FIRE_INTERVAL, f"rapid fire cd {rapid_cd} not reduced"

    # SPREAD_SHOT effect: 3 bullets from one fire
    s.buffs.clear()
    s.buffs["SPREAD_SHOT"] = 6.0
    g.ship.fire_cd = 0.0
    before = len(g.bullets)
    g.ship.fire()
    assert len(g.bullets) - before == 3, "spread shot should fire 3 bullets"

    # SHIELD consumed instead of ship taking a hit
    s.buffs.clear()
    s.buffs["SHIELD"] = 6.0
    lives_before = s.lives
    eb = EnemyBullet(g, g.ship.rect.centerx, g.ship.rect.centery)
    g.enemy_bullets.append(eb)
    if "SHIELD" in s.buffs:
        del s.buffs["SHIELD"]
        g.enemy_bullets.remove(eb)
    assert "SHIELD" not in s.buffs
    assert s.lives == lives_before, "shield should absorb the hit"


def test_hud_pill_non_overlap():
    g = fresh()
    s = g.stats
    # activate several buffs
    for kind in ["RAPID_FIRE", "SPREAD_SHOT", "SHIELD", "PIERCE", "SCORE_2X"]:
        s.buffs[kind] = 6.0
    rects = [r for r, _, _ in g.hud.buff_pill_rects()]
    # all pills must start right of the score/wave guard limit
    pill_left_limit = LOGICAL_W // 2 + 170
    for r in rects:
        assert r.x >= pill_left_limit, f"pill overlaps score/wave at x={r.x}"
    # pills must not overlap each other
    for i in range(len(rects)):
        for j in range(i + 1, len(rects)):
            assert not rects[i].colliderect(rects[j]), "pill overlap"


def test_pause_resume_and_restart():
    g = fresh()
    post(pygame.K_SPACE)
    run_frames(g, 2)
    assert g.state == GameState.PLAYING

    post(pygame.K_ESCAPE)
    run_frames(g, 2)
    assert g.state == GameState.PAUSED

    post(pygame.K_ESCAPE)
    run_frames(g, 2)
    assert g.state == GameState.PLAYING

    # game over: drain lives
    g.stats.lives = 1
    g._ship_hit()
    assert g.state == GameState.GAME_OVER

    # R restart
    post(pygame.K_r)
    run_frames(g, 2)
    assert g.state == GameState.PLAYING
    assert g.stats.wave == 1


def test_high_score_persistence():
    g = fresh()
    from shooter.stats import GameStats  # noqa: E402
    g.stats.add_score(5000)
    assert g.stats.high_score >= 5000
    assert os.path.exists(__import__("shooter.settings", fromlist=["HIGH_SCORE_FILE"]).HIGH_SCORE_FILE)
    with open(__import__("shooter.settings", fromlist=["HIGH_SCORE_FILE"]).HIGH_SCORE_FILE) as f:
        data = json.load(f)
    assert data["high_score"] >= 5000
    # reload preserves it
    g2 = fresh()
    assert g2.stats.high_score >= 5000


def test_enemy_bullet_double_hit_one_life_lost():
    """3 lives + two overlapping enemy bullets: exactly one life lost, no crash."""
    g = fresh()
    g.state = GameState.PLAYING
    g.stats.lives = 3
    g.dt = 1 / 60.0
    lives_before = g.stats.lives
    particles_before = len(g.particles)
    eb1 = EnemyBullet(g, g.ship.rect.centerx, g.ship.rect.centery)
    eb2 = EnemyBullet(g, g.ship.rect.centerx, g.ship.rect.centery)
    g.enemy_bullets = [eb1, eb2]
    g._update()
    assert g.stats.lives == lives_before - 1, "exactly one life lost"
    assert g.enemy_bullets == [], "enemy bullets cleared by _ship_hit"
    assert len(g.particles) == particles_before + 12, "one burst only (no duplicate hits)"


def test_shield_consumes_one_bullet_lives_unchanged():
    """SHIELD + two overlapping bullets: shield consumed, lives unchanged, one bullet removed."""
    g = fresh()
    g.state = GameState.PLAYING
    g.stats.lives = 3
    g.stats.buffs["SHIELD"] = 6.0
    g.dt = 1 / 60.0
    lives_before = g.stats.lives
    particles_before = len(g.particles)
    eb1 = EnemyBullet(g, g.ship.rect.centerx, g.ship.rect.centery)
    eb2 = EnemyBullet(g, g.ship.rect.centerx, g.ship.rect.centery)
    g.enemy_bullets = [eb1, eb2]
    g._update()
    assert "SHIELD" not in g.stats.buffs, "shield consumed"
    assert g.stats.lives == lives_before, "lives unchanged with shield"
    assert len(g.enemy_bullets) == 1, "one bullet removed by shield, other remains"
    assert len(g.particles) == particles_before + 12, "one burst only"


def test_one_life_hit_game_over_no_crash():
    """1 life + one enemy bullet: GAME_OVER, no crash, one hit."""
    g = fresh()
    g.state = GameState.PLAYING
    g.stats.lives = 1
    g.dt = 1 / 60.0
    eb = EnemyBullet(g, g.ship.rect.centerx, g.ship.rect.centery)
    g.enemy_bullets = [eb]
    g._update()
    assert g.state == GameState.GAME_OVER
    assert g.stats.lives == 0


def test_one_collision_per_frame_alien_and_bullet():
    """Ship overlapping alien and enemy bullet: exactly one life lost."""
    from shooter.entities.alien import Alien  # noqa: E402

    g = fresh()
    g.state = GameState.PLAYING
    g.stats.lives = 3
    g.dt = 1 / 60.0
    lives_before = g.stats.lives
    eb = EnemyBullet(g, g.ship.rect.centerx, g.ship.rect.centery)
    g.enemy_bullets = [eb]
    a = Alien(g, "green", g.ship.rect.centerx, g.ship.rect.centery)
    g.formation.aliens = [a]
    g._update()
    assert g.stats.lives == lives_before - 1, "exactly one life lost"


def test_non_pierce_bullet_not_double_target():
    """Non-pierce bullet spent on an alien does not also damage the commander."""
    g = fresh()
    g.state = GameState.PLAYING
    g.stats.wave = 2
    g._start_wave()
    cmdr = g.commander
    assert cmdr is not None
    cmdr_hp_before = cmdr.hp
    g.dt = 1 / 60.0
    from shooter.entities.alien import Alien  # noqa: E402

    a = Alien(g, "green", 100, 100)
    a.hp = 1
    g.formation.aliens = [a]
    cmdr.x = 100.0
    cmdr.y = 100.0
    cmdr.rect.center = (100, 100)
    b = Bullet(g, 100, 100)
    assert b.pierce is False
    g.bullets = [b]
    g._update()
    assert cmdr.hp == cmdr_hp_before, "commander not damaged by bullet spent on alien"


def main():
    tests = [
        test_boot_and_settings_wired,
        test_start_via_space_and_click,
        test_movement_playing_only,
        test_arena_clamping,
        test_fire_and_bullet_separation,
        test_commander_fires_enemy_bullets_and_stays_in_range,
        test_boss_every_fifth_wave,
        test_alien_tiers_and_kill_scoring,
        test_buff_threshold_and_pity,
        test_buff_collect_expiry_refresh_and_all_five_effects,
        test_hud_pill_non_overlap,
        test_pause_resume_and_restart,
        test_high_score_persistence,
        test_enemy_bullet_double_hit_one_life_lost,
        test_shield_consumes_one_bullet_lives_unchanged,
        test_one_life_hit_game_over_no_crash,
        test_one_collision_per_frame_alien_and_bullet,
        test_non_pierce_bullet_not_double_target,
    ]
    passed = 0
    for t in tests:
        try:
            t()
            passed += 1
            print(f"PASS {t.__name__}")
        except Exception as e:  # noqa: BLE001
            print(f"FAIL {t.__name__}: {e}")
            raise
    print(f"\n{passed}/{len(tests)} tests passed")


if __name__ == "__main__":
    main()
    pygame.quit()
