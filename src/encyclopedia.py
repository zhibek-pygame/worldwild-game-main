import pygame
import os

pygame.init()

# ==============================
# COLORS
# ==============================

SAND = (222, 194, 145)
LIGHT_SAND = (244, 226, 190)
DARK_GREEN = (35, 65, 43)
FOREST = (48, 83, 54)
OLIVE = (112, 119, 65)
GOLD = (207, 157, 75)
BROWN = (111, 75, 48)
WHITE = (255, 248, 229)
LOCKED = (130, 119, 98)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ANIMAL_FOLDER = os.path.join(BASE_DIR, "assets", "animals")


# ==============================
# ANIMAL DATABASE
# Названия должны совпадать с animals.py
# ==============================

ANIMAL_INFO = {
    "Lion": (
        "Лев", "Король саванны",
        "Львы живут группами, которые называются прайдами. Они отдыхают большую часть дня.",
        "Млекопитающее", "lion.png"
    ),

    "Lioness": (
        "Львица", "Защитница прайда",
        "Львицы заботятся о детёнышах и вместе добывают пищу для прайда.",
        "Млекопитающее", "lioness.png"
    ),

    "Zebra": (
        "Зебра", "Полосатая жительница",
        "У каждой зебры уникальный узор полос. Обычно зебры живут стадами.",
        "Млекопитающее", "zebra.png"
    ),

    "Giraffe": (
        "Жираф", "Высокий гигант",
        "Жирафы используют длинный язык, чтобы доставать листья с высоких деревьев.",
        "Млекопитающее", "giraffe.png"
    ),

    "Parrot": (
        "Попугай", "Яркая птица",
        "Попугаи обладают сильным клювом и могут имитировать различные звуки.",
        "Птица", "parrot.png"
    ),

    "Leopard": (
        "Леопард", "Тихий охотник",
        "Леопарды отлично лазают по деревьям и могут переносить добычу на ветви.",
        "Млекопитающее", "leopard.png"
    ),

    "Baboon": (
        "Бабуин", "Умный примат",
        "Бабуины живут большими группами и используют разные звуки для общения.",
        "Млекопитающее", "baboon.png"
    ),

    "Hippo": (
        "Бегемот", "Хозяин водоёма",
        "Бегемоты проводят много времени в воде, чтобы сохранять прохладу.",
        "Млекопитающее", "hippo.png"
    ),

    "Crocodile": (
        "Крокодил", "Древний хищник",
        "Крокодилы прекрасно приспособлены к жизни в воде.",
        "Рептилия", "crocodile.png"
    ),

    "Flamingo": (
        "Фламинго", "Розовая птица",
        "Фламинго часто собираются большими колониями и питаются мелкими водными организмами.",
        "Птица", "flamingo.png"
    ),

    "Turtle": (
        "Черепаха", "Спокойный путешественник",
        "Черепахи имеют прочный панцирь, который защищает их тело.",
        "Рептилия", "turtle.png"
    ),

    "Rhino": (
        "Носорог", "Сильный великан",
        "Носороги питаются растениями. Их рога состоят из кератина.",
        "Млекопитающее", "rhino.png"
    ),

    "Eagle": (
        "Орёл", "Повелитель неба",
        "Орлы обладают острым зрением и сильными крыльями.",
        "Птица", "eagle.png"
    ),

    "Antelope": (
        "Антилопа", "Быстрая жительница",
        "Антилопы питаются растениями и часто передвигаются стадами.",
        "Млекопитающее", "antelope.png"
    ),

    "Elephant": (
        "Слон", "Гигант саванны",
        "Слоны используют хобот для дыхания, питья воды и захвата предметов.",
        "Млекопитающее", "elephant.png"
    ),

    "Gazelle": (
        "Газель", "Быстрая бегунья",
        "Газели известны своей скоростью и способностью совершать высокие прыжки.",
        "Млекопитающее", "gazelle.png"
    ),

    "Wildebeest": (
        "Гну", "Путешественник саванны",
        "Гну совершают большие сезонные миграции в поисках свежей травы и воды.",
        "Млекопитающее", "wildebeest.png"
    )
}


class Encyclopedia:

    def __init__(self, screen, width, height):

        self.screen = screen
        self.width = width
        self.height = height

        self.active = False
        self.discovered = set()

        self.selected = None
        self.scroll = 0

        self.title_font = pygame.font.SysFont(
            "georgia", 38, bold=True
        )

        self.subtitle_font = pygame.font.SysFont(
            "arial", 17
        )

        self.name_font = pygame.font.SysFont(
            "georgia", 23, bold=True
        )

        self.text_font = pygame.font.SysFont(
            "arial", 17
        )

        self.small_font = pygame.font.SysFont(
            "arial", 14
        )

        self.button_font = pygame.font.SysFont(
            "arial", 18, bold=True
        )

        self.card_width = 210
        self.card_height = 155
        self.card_gap = 17

        self.animal_images = {}

        self.load_animal_images()

    # ==============================
    # LOAD IMAGES
    # ==============================

    def load_animal_images(self):

        for animal, info in ANIMAL_INFO.items():

            filename = info[4]
            path = os.path.join(ANIMAL_FOLDER, filename)

            try:
                image = pygame.image.load(path).convert_alpha()
                self.animal_images[animal] = image

                print(f"[ENCYCLOPEDIA] Loaded: {filename}")

            except (pygame.error, FileNotFoundError):

                self.animal_images[animal] = None

                print(f"[ENCYCLOPEDIA] Image not found: {path}")

    # ==============================
    # DRAW ANIMAL IMAGE
    # ==============================

    def draw_image(self, animal, rect):

        image = self.animal_images.get(animal)

        if image is None:

            pygame.draw.rect(
                self.screen,
                (198, 183, 151),
                rect,
                border_radius=10
            )

            question = self.name_font.render(
                "?", True, LOCKED
            )

            self.screen.blit(
                question,
                question.get_rect(center=rect.center)
            )

            return

        original_width, original_height = image.get_size()

        scale = min(
            rect.width / original_width,
            rect.height / original_height
        )

        new_width = max(1, int(original_width * scale))
        new_height = max(1, int(original_height * scale))

        scaled_image = pygame.transform.smoothscale(
            image,
            (new_width, new_height)
        )

        image_rect = scaled_image.get_rect(
            center=rect.center
        )

        self.screen.blit(scaled_image, image_rect)

    # ==============================
    # DISCOVERY SYSTEM
    # ==============================

    def discover(self, animal_name):

        if not animal_name:
            return False

        animal_name = str(animal_name).strip()

        for key in ANIMAL_INFO:

            if key.lower() == animal_name.lower():

                if key not in self.discovered:

                    self.discovered.add(key)

                    print(
                        f"[ENCYCLOPEDIA] Discovered: {key}"
                    )

                    return True

                return False

        print(
            f"[ENCYCLOPEDIA] Unknown animal: {animal_name}"
        )

        return False

    def is_discovered(self, animal_name):
        return animal_name in self.discovered

    # ==============================
    # OPEN / CLOSE
    # ==============================

    def open(self):

        self.active = True
        self.selected = None
        self.scroll = 0

    def close(self):

        self.active = False
        self.selected = None

    # ==============================
    # TEXT
    # ==============================

    def draw_centered(self, text, font, color, y):

        surface = font.render(str(text), True, color)

        self.screen.blit(
            surface,
            (
                self.width // 2 - surface.get_width() // 2,
                y
            )
        )

    def draw_centered_card(
        self, text, font, color, center_x, y
    ):

        surface = font.render(str(text), True, color)

        self.screen.blit(
            surface,
            (
                center_x - surface.get_width() // 2,
                y
            )
        )

    # ==============================
    # BUTTONS
    # ==============================

    def draw_button(self, rect, text, mouse_pos):

        hovered = rect.collidepoint(mouse_pos)

        color = GOLD if hovered else FOREST

        pygame.draw.rect(
            self.screen,
            color,
            rect,
            border_radius=12
        )

        pygame.draw.rect(
            self.screen,
            LIGHT_SAND,
            rect,
            2,
            border_radius=12
        )

        label = self.button_font.render(
            text, True, WHITE
        )

        self.screen.blit(
            label,
            label.get_rect(center=rect.center)
        )

    # ==============================
    # BACKGROUND
    # ==============================

    def draw_background(self):

        self.screen.fill(SAND)

        pygame.draw.rect(
            self.screen,
            LIGHT_SAND,
            (0, 0, self.width, 105)
        )

        pygame.draw.rect(
            self.screen,
            DARK_GREEN,
            (0, 0, self.width, 9)
        )

        pygame.draw.circle(
            self.screen,
            (231, 207, 164),
            (self.width - 40, 45),
            85
        )

        pygame.draw.circle(
            self.screen,
            GOLD,
            (self.width - 40, 45),
            85,
            2
        )

        pygame.draw.line(
            self.screen,
            BROWN,
            (35, self.height - 48),
            (self.width - 35, self.height - 48),
            2
        )

    # ==============================
    # HEADER
    # ==============================

    def draw_header(self):

        self.draw_centered(
            "WILDLIFE ENCYCLOPEDIA",
            self.title_font,
            DARK_GREEN,
            22
        )

        self.draw_centered(
            "YOUR SAFARI FIELD JOURNAL",
            self.subtitle_font,
            BROWN,
            67
        )

        count = len(self.discovered)
        total = len(ANIMAL_INFO)

        progress = self.subtitle_font.render(
            f"DISCOVERED: {count}/{total}",
            True,
            DARK_GREEN
        )

        self.screen.blit(progress, (35, 78))

    # ==============================
    # ANIMAL COLLECTION
    # ==============================

    def draw_collection(self):

        mouse_pos = pygame.mouse.get_pos()

        columns = 4
        start_x = 42
        start_y = 145

        names = list(ANIMAL_INFO.keys())

        for index, animal in enumerate(names):

            col = index % columns
            row = index // columns

            x = start_x + col * (
                self.card_width + self.card_gap
            )

            y = start_y + row * (
                self.card_height + 14
            ) - self.scroll

            rect = pygame.Rect(
                x, y,
                self.card_width,
                self.card_height
            )

            if (
                y + self.card_height < 110
                or y > self.height - 60
            ):
                continue

            discovered = animal in self.discovered
            hovered = rect.collidepoint(mouse_pos)

            card_color = (
                (250, 235, 205)
                if discovered
                else (207, 190, 157)
            )

            if hovered:
                card_color = (255, 242, 213)

            pygame.draw.rect(
                self.screen,
                card_color,
                rect,
                border_radius=14
            )

            pygame.draw.rect(
                self.screen,
                GOLD if discovered else LOCKED,
                rect,
                2,
                border_radius=14
            )

            if discovered:

                image_rect = pygame.Rect(
                    rect.x + 12,
                    rect.y + 8,
                    rect.width - 24,
                    88
                )

                self.draw_image(animal, image_rect)

                animal_name = ANIMAL_INFO[animal][0]

                self.draw_centered_card(
                    animal_name,
                    self.name_font,
                    DARK_GREEN,
                    rect.centerx,
                    rect.y + 101
                )

                self.draw_centered_card(
                    "DISCOVERED",
                    self.small_font,
                    OLIVE,
                    rect.centerx,
                    rect.y + 132
                )

            else:

                pygame.draw.circle(
                    self.screen,
                    (198, 183, 151),
                    rect.center,
                    29
                )

                question = self.name_font.render(
                    "?", True, LOCKED
                )

                self.screen.blit(
                    question,
                    question.get_rect(center=rect.center)
                )

                self.draw_centered_card(
                    "NOT DISCOVERED",
                    self.small_font,
                    LOCKED,
                    rect.centerx,
                    rect.y + 116
                )

    # ==============================
    # ANIMAL DETAILS
    # ==============================

    def draw_detail(self):

        if self.selected not in ANIMAL_INFO:
            return

        name, nickname, description, category, filename = (
            ANIMAL_INFO[self.selected]
        )

        panel = pygame.Rect(
            100,
            125,
            self.width - 200,
            self.height - 210
        )

        pygame.draw.rect(
            self.screen,
            LIGHT_SAND,
            panel,
            border_radius=22
        )

        pygame.draw.rect(
            self.screen,
            GOLD,
            panel,
            3,
            border_radius=22
        )

        self.draw_centered(
            name.upper(),
            self.title_font,
            DARK_GREEN,
            145
        )

        self.draw_centered(
            nickname,
            self.name_font,
            BROWN,
            190
        )

        image_rect = pygame.Rect(
            self.width // 2 - 150,
            230,
            300,
            175
        )

        self.draw_image(self.selected, image_rect)

        self.draw_centered(
            "ANIMAL DISCOVERED",
            self.button_font,
            FOREST,
            420
        )

        self.draw_centered(
            "CATEGORY: " + category.upper(),
            self.text_font,
            BROWN,
            455
        )

        words = description.split()

        lines = []
        current = ""

        for word in words:

            test = current + word + " "

            if self.text_font.size(test)[0] > panel.width - 100:

                lines.append(current)
                current = word + " "

            else:
                current = test

        if current:
            lines.append(current)

        for i, line in enumerate(lines):

            self.draw_centered(
                line,
                self.text_font,
                DARK_GREEN,
                500 + i * 25
            )

    # ==============================
    # EVENTS
    # ==============================

    def handle_event(self, event):

        if not self.active:
            return

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:

                if self.selected:
                    self.selected = None
                else:
                    self.close()

            elif event.key == pygame.K_UP:

                self.scroll = max(0, self.scroll - 35)

            elif event.key == pygame.K_DOWN:

                self.scroll += 35

        if event.type == pygame.MOUSEWHEEL:

            self.scroll = max(
                0,
                self.scroll - event.y * 35
            )

        if (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
        ):

            if self.selected:
                return

            columns = 4
            start_x = 42
            start_y = 145

            for index, animal in enumerate(ANIMAL_INFO):

                col = index % columns
                row = index // columns

                x = start_x + col * (
                    self.card_width + self.card_gap
                )

                y = start_y + row * (
                    self.card_height + 14
                ) - self.scroll

                rect = pygame.Rect(
                    x, y,
                    self.card_width,
                    self.card_height
                )

                if rect.collidepoint(event.pos):

                    if animal in self.discovered:
                        self.selected = animal

                    return

    # ==============================
    # DRAW
    # ==============================

    def draw(self):

        if not self.active:
            return

        self.draw_background()
        self.draw_header()

        if self.selected:
            self.draw_detail()
        else:
            self.draw_collection()

        mouse_pos = pygame.mouse.get_pos()

        if self.selected:

            back_rect = pygame.Rect(
                self.width // 2 - 85,
                self.height - 78,
                170,
                42
            )

            self.draw_button(
                back_rect,
                "BACK",
                mouse_pos
            )

        else:

            close_rect = pygame.Rect(
                self.width - 180,
                self.height - 72,
                145,
                42
            )

            self.draw_button(
                close_rect,
                "CLOSE",
                mouse_pos
            )

    # ==============================
    # BUTTON CLICKS
    # ==============================

    def click_buttons(self, event):

        if (
            event.type != pygame.MOUSEBUTTONDOWN
            or event.button != 1
            or not self.active
        ):
            return

        if self.selected:

            back_rect = pygame.Rect(
                self.width // 2 - 85,
                self.height - 78,
                170,
                42
            )

            if back_rect.collidepoint(event.pos):
                self.selected = None

        else:

            close_rect = pygame.Rect(
                self.width - 180,
                self.height - 72,
                145,
                42
            )

            if close_rect.collidepoint(event.pos):
                self.close()
