import json
import os
from .settings import HIGH_SCORE_FILE, SHIP_LIMIT


class GameStats:
    def __init__(self):
        self.high_score = self._load()
        self.reset_run()

    def _load(self):
        try:
            with open(HIGH_SCORE_FILE) as f:
                return json.load(f).get('high_score', 0)
        except Exception:
            return 0

    def save_high_score(self):
        try:
            with open(HIGH_SCORE_FILE, 'w') as f:
                json.dump({'high_score': self.high_score}, f)
        except Exception:
            pass

    def reset_run(self):
        self.score = 0
        self.lives = SHIP_LIMIT
        self.wave = 1
        self.combo = 0
        self.kills_since_buff = 0
        self.pity = 0
        self.buffs = {}
        self.boss_active = False
        self.game_over = False

    def add_score(self, v):
        self.score += v
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()
