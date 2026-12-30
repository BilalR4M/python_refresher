class Settings:
    """A class to store all settings for Alien Invasion."""

    def __init__(self):
        """Initialize the game settings."""
        # Screen settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)

        # Ship settings
        self.ship_speed = 1.5
        self.ship_limit = 3

        # Bullet settings
        self.bullet_speed = 2.5
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3

        # Alien settings
        self.alien_speed = 1.0
        self.fleet_drop_speed = 10
        self.fleet_direction = 1

        # Alien type definitions: name -> (color, speed_mult, points, size)
        self.alien_types = {
            'green': ((0, 180, 0), 1.0, 50, (40, 30)),
            'yellow': ((220, 200, 0), 1.3, 100, (40, 30)),
            'red': ((200, 40, 40), 1.7, 150, (40, 30)),
        }
        # Rows from top assigned by type index
        self.alien_row_types = ['green', 'green', 'yellow', 'yellow', 'red']

        # Boss settings
        self.boss_speed = 2.0
        self.boss_hp = 20
        self.boss_size = (120, 80)
        self.boss_color = (120, 0, 160)
        self.boss_drop_speed = 5
        self.boss_points = 1000

        # Muzzle flash
        self.flash_duration = 120

        # Level banner
        self.level_banner_duration = 1500

        # How quickly the game speeds up
        self.speedup_scale = 1.1
        self.score_scale = 1.5

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Initialize settings that change throughout the game."""
        self.ship_speed = 1.5
        self.bullet_speed = 2.5
        self.alien_speed = 1.0
        self.fleet_direction = 1
        self.alien_points = 50
        self.boss_hp = 20

    def increase_speed(self):
        """Increase speed settings and alien point values."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.boss_hp = int(self.boss_hp * self.speedup_scale)
        self.alien_points = int(self.alien_points * self.score_scale)
