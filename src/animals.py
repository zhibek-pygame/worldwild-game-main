import pygame
import math

class Animal:
    def __init__(self, name, data, x, ground_y):
        self.name = name
        self.original_image = data["image"]
        self.offset_y = data["offset_y"]
        self.ground_y = ground_y

        self.rect = self.original_image.get_rect()
        self.rect.x = x
        self.rect.bottom = ground_y - self.offset_y + 2

        self.discovered = False
        self.start_x = float(x)
        self.exact_x = float(x)
        self.direction = 1
        self.timer = 0
        self.font = pygame.font.SysFont("Arial", 19, bold=True)

    def update(self):
        self.timer += 1
        # Птицы в воздухе двигаются чуть быстрее наземных животных
        speed = 1.0 if self.offset_y > 100 else 0.65
        self.exact_x += self.direction * speed
        self.rect.x = int(self.exact_x)

        if abs(self.exact_x - self.start_x) > 85:
            self.direction *= -1

    def can_discover(self, player):
        return not self.discovered and abs(player.rect.centerx - self.rect.centerx) < 130

    def draw(self, screen, camera_x, player):
        img = self.original_image
        if self.direction < 0:
            img = pygame.transform.flip(img, True, False)

        # Лёгкое покачивание при движении
        bob_y = math.sin(self.timer * 0.1) * (6 if self.offset_y > 100 else 2)

        draw_x = self.rect.x - camera_x
        draw_y = self.rect.y + bob_y

        # Тень под животным на земле
        shadow_w = max(30, self.rect.width - 20)
        shadow = pygame.Surface((shadow_w, 12), pygame.SRCALPHA)
        pygame.draw.ellipse(shadow, (0, 0, 0, 85), shadow.get_rect())
        screen.blit(shadow, (draw_x + (self.rect.width - shadow_w) // 2, self.ground_y - 4))

        screen.blit(img, (draw_x, draw_y))

        # Простая подсказка над головой
        if self.can_discover(player):
            prompt = self.font.render(f"Нажми [E], чтобы изучить: {self.name}", True, (255, 240, 80))
            bg = pygame.Surface((prompt.get_width() + 16, prompt.get_height() + 8), pygame.SRCALPHA)
            bg.fill((0, 0, 0, 190))
            bg_x = draw_x + self.rect.width // 2 - bg.get_width() // 2
            bg_y = draw_y - 38
            screen.blit(bg, (bg_x, bg_y))
            screen.blit(prompt, (bg_x + 8, bg_y + 4))
        elif self.discovered:
            check = self.font.render("✓ Изучено", True, (120, 255, 120))
            screen.blit(check, (draw_x + self.rect.width // 2 - check.get_width() // 2, draw_y - 28))
