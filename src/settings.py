import pygame

GAME_TITLE = "Wild World Safari Rescue"

SCREEN_WIDTH = 1200 #размер окна
SCREEN_HEIGHT = 700
WIDTH = SCREEN_WIDTH
HEIGHT = SCREEN_HEIGHT
WORLD_WIDTH = 3000

GRAVITY = 0.8
JUMP_POWER = -15
GROUND_Y = 570

FPS = 60 #количество кадров в секунду

TILE_SIZE = 64 #размер игрового блока. В игре каждый блок будет состоять из отдельных блоков

PLAYER_SPEED = 4

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

GREEN = (80, 160, 70)
DARK_GREEN = (35, 100, 45)

YELLOW = (245, 200, 70)
BROWN = (120, 80, 45)

BLUE = (70, 150, 220)
RED = (210, 60, 60)

WINDOW_FLAGS = pygame.RESIZABLE

STARTING_COINS = 0 #начальные характеристики игрока
STARTING_XP = 0
PLAYER_MAX_HEALTH = 100


