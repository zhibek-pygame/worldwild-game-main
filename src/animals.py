import pygame
import math


class Animal:
    def __init__(self, name, data, x, ground_y):
        self.name = name

        self.original_image = data["image"]
        self.offset_y = data.get("offset_y", 0)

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

        # Небольшое движение животного
        self.exact_x += self.direction * 0.5

        if self.exact_x > self.start_x + 35:
            self.direction = -1

        elif self.exact_x < self.start_x - 35:
            self.direction = 1

        self.rect.x = int(self.exact_x)

    def can_discover(self, player):
        return (
            not self.discovered
            and abs(player.rect.centerx - self.rect.centerx) < 130
        )

    def discover(self, encyclopedia):
        """
        Отмечает животное как изученное
        и добавляет его в энциклопедию.
        """

        if self.discovered:
            return False

        self.discovered = True

        if encyclopedia is not None:
            encyclopedia.discover(self.name)

        return True

    def draw(self, screen, camera_x, player):
        draw_x = self.rect.x - camera_x
        draw_y = self.rect.y

        # Отрисовка животного
        screen.blit(
            self.original_image,
            (draw_x, draw_y)
        )

        # Подсказка для изучения
        if self.can_discover(player):
            if not self.discovered:
                hint = self.font.render(
                    f"Нажми [E], чтобы изучить: {self.name}",
                    True,
                    (255, 255, 255)
                )

                hint_bg = pygame.Surface(
                    (hint.get_width() + 20, hint.get_height() + 12),
                    pygame.SRCALPHA
                )

                pygame.draw.rect(
                    hint_bg,
                    (20, 35, 20, 210),
                    hint_bg.get_rect(),
                    border_radius=8
                )

                hint_x = draw_x + self.rect.width // 2 - hint.get_width() // 2
                hint_y = draw_y - 45

                screen.blit(
                    hint_bg,
                    (hint_x - 10, hint_y - 6)
                )

                screen.blit(
                    hint,
                    (hint_x, hint_y)
                )

            else:
                studied = self.font.render(
                    "✓ Изучено",
                    True,
                    (120, 255, 120)
                )

                screen.blit(
                    studied,
                    (
                        draw_x + self.rect.width // 2 - studied.get_width() // 2,
                        draw_y - 35
                    )
                )
