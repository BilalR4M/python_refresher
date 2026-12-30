import array
import math
import pygame


class SFX:
    def __init__(self):
        self.muted = False
        self.sounds = {}
        try:
            pygame.mixer.init(frequency=22050, size=-16, channels=1)
            self._build()
        except Exception:
            pass

    def _tone(self, freq, dur, vol=0.3, wave='sine'):
        n = int(22050 * dur)
        buf = array.array('h')
        for i in range(n):
            t = i / 22050
            if wave == 'sine':
                v = math.sin(2 * math.pi * freq * t)
            else:
                v = 1 if math.sin(2 * math.pi * freq * t) >= 0 else -1
            env = 1 - (i / n)
            buf.append(int(v * vol * 32767 * env))
        try:
            return pygame.mixer.Sound(buffer=buf.tobytes())
        except Exception:
            return None

    def _build(self):
        self.sounds['shoot'] = self._tone(880, 0.06)
        self.sounds['hit'] = self._tone(300, 0.08, wave='square' if False else 'sine')
        self.sounds['explosion'] = self._tone(120, 0.25)
        self.sounds['pickup'] = self._tone(1200, 0.12)
        self.sounds['level'] = self._tone(660, 0.2)

    def play(self, name):
        if self.muted:
            return
        s = self.sounds.get(name)
        if s:
            try:
                s.play()
            except Exception:
                pass

    def toggle_mute(self):
        self.muted = not self.muted
