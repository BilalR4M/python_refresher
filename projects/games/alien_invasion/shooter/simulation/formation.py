from ..settings import ALIEN_SPEED, FLEET_DROP, LOGICAL_W


class Formation:
    def __init__(self, game):
        self.game = game
        self.aliens = []
        self.direction = 1
        self.speed = ALIEN_SPEED

    def build(self, wave):
        self.aliens = []
        rows = 4 if wave < 5 else 3
        types = ['green', 'green', 'amber', 'crimson']
        for r in range(rows):
            t = types[min(r, len(types)-1)]
            for c in range(8):
                x = 80 + c * 60
                y = 90 + r * 46
                self.aliens.append(self.game.make_alien(t, x, y))

    def update(self, dt, arena):
        dx = self.speed * self.direction * (1 + (self.game.stats.wave-1)*0.08)
        drop = False
        for a in self.aliens:
            a.update(dt, dx, 0)
        for a in self.aliens:
            if a.rect.right >= arena.right or a.rect.left <= arena.left:
                drop = True
                break
        if drop:
            self.direction *= -1
            for a in self.aliens:
                a.y += FLEET_DROP
                a.rect.centery = int(a.y)

    def alive(self):
        return [a for a in self.aliens if a.hp > 0]

    def prune(self):
        self.aliens = [a for a in self.aliens if a.hp > 0]
