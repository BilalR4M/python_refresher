import json
import os


class GameStats:
    """Track statistics for Alien Invasion."""

    def __init__(self, ai_game):
        """Initialize statistics."""
        self.settings = ai_game.settings
        self.high_score_file = os.path.join(os.path.dirname(__file__), 'high_score.json')
        self.high_score = self._load_high_score()
        self.reset_stats()
        self.game_active = False
        self.boss_active = False

    def _load_high_score(self):
        try:
            with open(self.high_score_file, 'r') as f:
                return json.load(f).get('high_score', 0)
        except (FileNotFoundError, json.JSONDecodeError, OSError):
            return 0

    def save_high_score(self):
        try:
            with open(self.high_score_file, 'w') as f:
                json.dump({'high_score': self.high_score}, f)
        except OSError:
            pass

    def reset_stats(self):
        """Initialize statistics that can change during the game."""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1
        self.boss_active = False
        self.boss_hp = self.settings.boss_hp
