import pygame
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SOUNDS_DIR = os.path.join(BASE_DIR, "..", "assets", "sounds")

class SoundManager:
    def __init__(self):
        self.enabled = True
        self.muted = False
        try:
            pygame.mixer.init()
            self.snd_jump = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "jump.mp3"))
            self.snd_bonus = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "bonus.mp3"))
            self.snd_hurt = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "hurt.mp3"))
            self.snd_discover = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "discover.mp3"))

            pygame.mixer.music.load(os.path.join(SOUNDS_DIR, "bg_music.mp3"))
            pygame.mixer.music.set_volume(0.25)
            pygame.mixer.music.play(-1)
        except Exception:
            self.enabled = False

    def play(self, name):
        if not self.enabled or self.muted:
            return
        if name == "jump":
            self.snd_jump.play()
        elif name == "discover":
            self.snd_discover.play()
        elif name in ("bonus", "win"):
            self.snd_bonus.play()
        elif name == "hurt":
            self.snd_hurt.play()

    def toggle_mute(self):
        if not self.enabled:
            return
        self.muted = not self.muted
        pygame.mixer.music.set_volume(0 if self.muted else 0.25)

    def toggle(self):
        if not self.enabled:
            return False
        self.muted = not self.muted
        pygame.mixer.music.set_volume(0 if self.muted else 0.25)
        return not self.muted
