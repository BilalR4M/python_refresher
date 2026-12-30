import random
from ..settings import BUFF_KILL_THRESHOLD, BUFF_PITY_CAP, BUFF_DURATION, BUFF_BLINK
from ..entities.buff import BuffCapsule
from ..entities.particle import Popup


class BuffDirector:
    def __init__(self, game):
        self.game = game

    def on_kill(self):
        s = self.game.stats
        s.kills_since_buff += 1
        s.combo += 1
        s.pity += 1
        # Threshold spawns first (10 kills); pity guarantees a spawn at 20 kills
        # without a drop, so both counters reset together on a spawn.
        if s.kills_since_buff >= BUFF_KILL_THRESHOLD or s.pity >= BUFF_PITY_CAP:
            self.spawn_capsule()
            s.kills_since_buff = 0
            s.pity = 0

    def spawn_capsule(self):
        kind = random.choice(BuffCapsule.BUFFS)
        cap = BuffCapsule(self.game, 480, 80, kind)
        self.game.buffs_list.append(cap)
    def reset(self):
        s = self.game.stats
        s.kills_since_buff = 0
        s.combo = 0
        s.buffs = {}
        self.game.buffs_list = []

    def update(self, dt):
        s = self.game.stats
        # expire
        for k in list(s.buffs.keys()):
            s.buffs[k] -= dt
            if s.buffs[k] <= 0:
                del s.buffs[k]
        # capsule update
        arena = self.game.arena
        alive = []
        for c in self.game.buffs_list:
            if c.update(dt, arena):
                alive.append(c)
            else:
                continue
        self.game.buffs_list = alive

    def collect(self, capsule):
        s = self.game.stats
        kind = capsule.kind
        s.buffs[kind] = BUFF_DURATION  # refresh
        self.game.sfx.play('pickup')
        self.game.popups.append(Popup(capsule.rect.centerx, capsule.rect.centery, kind, (100, 220, 255)))
        self.game.buffs_list.remove(capsule)

    def blink(self, kind):
        rem = self.game.stats.buffs.get(kind, 0)
        return rem < BUFF_BLINK
