import pygame
import math
import array


class SoundManager:
    def __init__(self):
        self.enabled = True
        self.initialized = False

        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(
                    frequency=22050,
                    size=-16,
                    channels=1,
                    buffer=512
                )

            self.initialized = True

            self.snd_jump = self._make_tone(420, 0.15, 220)
            self.snd_discover = self._make_tone(660, 0.25, 330)
            self.snd_hurt = self._make_tone(180, 0.30, -90)
            self.snd_win = self._make_tone(520, 0.45, 400)
            self.snd_step = self._make_tone(190, 0.05, -60)
            self.snd_bonus = self._make_tone(800, 0.20, 250)

            self.snd_step.set_volume(0.5)

            self.bg_music = self._make_melody()
            self.bg_music.set_volume(0.1)

            self.music_channel = pygame.mixer.Channel(0)
            self.music_channel.play(self.bg_music, loops=-1)

        except Exception as e:
            print("Sound error:", e)
            self.enabled = False

    def _make_tone(self, freq, duration, slide=0):
        sample_rate = 22050
        n_samples = int(sample_rate * duration)
        buf = array.array("h")

        for i in range(n_samples):
            t = i / sample_rate
            cur_freq = freq + slide * (i / n_samples)
            val = int(
                12000 *
                math.sin(2 * math.pi * cur_freq * t) *
                (1 - i / n_samples)
            )
            buf.append(val)

        return pygame.mixer.Sound(buffer=buf)

    def _make_melody(self):
        sample_rate = 22050
        notes = [261, 329, 392, 329, 293, 349, 440, 349]
        note_dur = 0.35
        buf = array.array("h")

        for freq in notes:
            n_samples = int(sample_rate * note_dur)

            for i in range(n_samples):
                t = i / sample_rate
                val = int(
                    5000 *
                    math.sin(2 * math.pi * freq * t) *
                    (1 - 0.5 * i / n_samples)
                )
                buf.append(val)

        return pygame.mixer.Sound(buffer=buf)

    def toggle(self):
        self.enabled = not self.enabled

        if not self.initialized:
            return self.enabled

        if self.enabled:
            self.music_channel.unpause()
        else:
            self.music_channel.pause()

        return self.enabled

    def play(self, name):
        if not self.enabled or not self.initialized:
            return

        sound = {
            "jump": self.snd_jump,
            "discover": self.snd_discover,
            "hurt": self.snd_hurt,
            "win": self.snd_win,
            "step": self.snd_step,
            "bonus": self.snd_bonus
        }.get(name)

        if sound:
            sound.play()
