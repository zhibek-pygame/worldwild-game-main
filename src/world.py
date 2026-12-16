import pygame
from settings import *
from assets import load_background

LEVELS = [
    {"name": "Уровень 1: Саванна", "bg": "backgrounds/savanna.png", "ground_y": 645},
    {"name": "Уровень 2: Тропический лес", "bg": "backgrounds/forest.png", "ground_y": 645},
    {"name": "Уровень 3: Долина реки", "bg": "backgrounds/river.png", "ground_y": 655},
    {"name": "Уровень 4: Каменные скалы", "bg": "backgrounds/rocks.png", "ground_y": 640},
    {"name": "Уровень 5: Зелёные равнины", "bg": "backgrounds/camp.png", "ground_y": 645},

]

class World:
    def __init__(self, level_index=0):
        info = LEVELS[level_index]
        self.level_name = info["name"]
        self.ground_y = info["ground_y"]

        half_w = WORLD_WIDTH // 2
        img_left = load_background(info["bg"], (half_w, HEIGHT))
        img_right = pygame.transform.flip(img_left, True, False)

        self.background = pygame.Surface((WORLD_WIDTH, HEIGHT))
        self.background.blit(img_left, (0, 0))
        self.background.blit(img_right, (half_w, 0))

    def draw(self, screen, camera_x):
        screen.blit(self.background, (-camera_x, 0))
