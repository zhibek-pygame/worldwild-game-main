import pygame


class Animal:

    def __init__(self, name, data, x, ground_y):

        self.name = name

        # Изображение животного
        self.original_image = data["image"]

        if self.original_image is None:
            raise ValueError(
                f"У животного {name} отсутствует изображение"
            )

        self.offset_y = data.get("offset_y", 0)

        # Положение животного
        self.ground_y = ground_y

        self.rect = self.original_image.get_rect()

        self.rect.x = x
        self.rect.bottom = ground_y - self.offset_y + 2

        # Состояние животного
        self.discovered = False

        # Движение
        self.start_x = float(x)
        self.exact_x = float(x)

        self.direction = 1
        self.timer = 0

        self.move_speed = 0.5
        self.move_distance = 35

        # Шрифты
        self.font = pygame.font.SysFont(
            "Arial",
            19,
            bold=True
        )

        self.small_font = pygame.font.SysFont(
            "Arial",
            17,
            bold=True
        )

        # Цвета
        self.text_color = (255, 255, 255)
        self.hint_color = (20, 35, 20, 220)
        self.discovered_color = (120, 255, 120)

    # =====================================
    # ДВИЖЕНИЕ ЖИВОТНОГО
    # =====================================

    def update(self):

        self.timer += 1

        self.exact_x += self.direction * self.move_speed

        if self.exact_x >= self.start_x + self.move_distance:
            self.direction = -1

        elif self.exact_x <= self.start_x - self.move_distance:
            self.direction = 1

        self.rect.x = round(self.exact_x)

    # =====================================
    # ПРОВЕРКА РАССТОЯНИЯ ДО ИГРОКА
    # =====================================

    def can_discover(self, player):

        if self.discovered:
            return False

        distance = abs(
            player.rect.centerx - self.rect.centerx
        )

        return distance < 130

    # =====================================
    # ИЗУЧЕНИЕ ЖИВОТНОГО
    # =====================================

    def discover(self, encyclopedia):

        if self.discovered:
            return False

        self.discovered = True

        if encyclopedia is not None:
            encyclopedia.discover(self.name)

        return True

    # =====================================
    # ОТРИСОВКА ПОДСКАЗКИ
    # =====================================

    def draw_hint(self, screen, draw_x, draw_y):

        hint = self.font.render(
            f"[E] Изучить: {self.name}",
            True,
            self.text_color
        )

        hint_bg = pygame.Surface(
            (
                hint.get_width() + 24,
                hint.get_height() + 14
            ),
            pygame.SRCALPHA
        )

        pygame.draw.rect(
            hint_bg,
            self.hint_color,
            hint_bg.get_rect(),
            border_radius=10
        )

        hint_x = (
            draw_x
            + self.rect.width // 2
            - hint.get_width() // 2
        )

        hint_y = draw_y - 45

        screen.blit(
            hint_bg,
            (
                hint_x - 12,
                hint_y - 7
            )
        )

        screen.blit(
            hint,
            (
                hint_x,
                hint_y
            )
        )

    # =====================================
    # ОТРИСОВКА СТАТУСА ИЗУЧЕНИЯ
    # =====================================

    def draw_discovered(self, screen, draw_x, draw_y):

        studied = self.small_font.render(
            "✓ Изучено",
            True,
            self.discovered_color
        )

        screen.blit(
            studied,
            (
                draw_x
                + self.rect.width // 2
                - studied.get_width() // 2,
                draw_y - 35
            )
        )

    # =====================================
    # ОТРИСОВКА ЖИВОТНОГО
    # =====================================

    def draw(self, screen, camera_x, player):

        draw_x = self.rect.x - camera_x
        draw_y = self.rect.y

        # Изображение
        screen.blit(
            self.original_image,
            (
                draw_x,
                draw_y
            )
        )

        # Подсказка или статус
        if self.can_discover(player):

            if not self.discovered:

                self.draw_hint(
                    screen,
                    draw_x,
                    draw_y
                )

        elif self.discovered:

            self.draw_discovered(
                screen,
                draw_x,
                draw_y
            )