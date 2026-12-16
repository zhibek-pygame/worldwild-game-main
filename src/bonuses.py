import pygame
import math

class Bonus:
    def __init__(self, kind, x, y):
        # kind может быть "star" (звезда +50 очков) или "heart" (аптечка +1 HP)
        self.kind = kind
        self.rect = pygame.Rect(x, y, 30, 30)
        self.base_y = float(y)
        self.timer = 0
        self.collected = False

    def update(self):
        # Плавное парение бонуса вверх-вниз в воздухе
        self.timer += 1
        self.rect.y = int(self.base_y + math.sin(self.timer * 0.08) * 6)

    def draw(self, screen, camera_x):
        if self.collected:
            return
        bx = self.rect.x - int(camera_x)
        by = self.rect.y

        if self.kind == "star":
            # Золотая звезда (+50 очков)
            cx, cy = bx + 15, by + 15
            points = []
            for i in range(10):
                angle = math.radians(i * 36 - 90)
                radius = 15 if i % 2 == 0 else 7
                points.append((cx + math.cos(angle) * radius, cy + math.sin(angle) * radius))
            pygame.draw.polygon(screen, (255, 220, 40), points)
            pygame.draw.polygon(screen, (255, 255, 200), points, 2)
        elif self.kind == "heart":
            # Красная аптечка (+1 HP)
            pygame.draw.rect(screen, (255, 255, 255), (bx, by, 30, 30), border_radius=6)
            pygame.draw.rect(screen, (220, 50, 50), (bx + 2, by + 2, 26, 26), border_radius=5)
            pygame.draw.rect(screen, (255, 255, 255), (bx + 12, by + 6, 6, 18))
            pygame.draw.rect(screen, (255, 255, 255), (bx + 6, by + 12, 18, 6))
