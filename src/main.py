
import pygame
import sys
import os

from settings import *
from encyclopedia import Encyclopedia
from player import Player
from world import World, LEVELS
from animals import Animal
from camera import Camera
from missions import Missions
from ui import UI
from assets import load_all_animals
from sounds import SoundManager
from bonuses import Bonus

pygame.init()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

screen = pygame.display.set_mode((WIDTH, HEIGHT))
encyclopedia = Encyclopedia(screen, WIDTH, HEIGHT)

pygame.display.set_caption(GAME_TITLE)
clock = pygame.time.Clock()

sounds = SoundManager()

background_path = os.path.join(
    BASE_DIR, "assets", "menu", "background.png"
)

menu_background = pygame.image.load(background_path).convert()
menu_background = pygame.transform.smoothscale(
    menu_background, (WIDTH, HEIGHT)
)

font_title = pygame.font.SysFont("Arial", 46, bold=True)
font_subtitle = pygame.font.SysFont("Arial", 23, bold=True)
font_btn = pygame.font.SysFont("Arial", 24, bold=True)
font_small = pygame.font.SysFont("Arial", 18)
font_rules = pygame.font.SysFont("Arial", 20)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 205, 95)

SAVANNA_GREEN = (76, 122, 52)
SAVANNA_OCHRE = (184, 118, 44)
SAVANNA_AMBER = (162, 92, 42)
SAVANNA_WOOD = (112, 72, 40)
SAVANNA_TERRA = (158, 56, 44)
SAVANNA_SLATE = (72, 96, 102)

GOLD_BORDER = (242, 198, 112)
GOLD_BRIGHT = (255, 228, 150)
DARK_WOOD = (38, 24, 14)

sound_enabled = sounds.enabled
notifications_enabled = True

notification_text = ""
notification_timer = 0

HIGHSCORE_FILE = os.path.join(BASE_DIR, "highscore.txt")


def load_high_score():
    if os.path.exists(HIGHSCORE_FILE):
        with open(HIGHSCORE_FILE, "r") as f:
            value = f.read().strip()
            if value.isdigit():
                return int(value)
    return 0


def save_high_score(new_score):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(new_score))


high_score = load_high_score()


def play_sound(name):
    sounds.play(name)


def notify(message):
    global notification_text, notification_timer

    if notifications_enabled:
        notification_text = message
        notification_timer = 2200


LEVEL_ANIMALS = (
    (("Lion", 600), ("Lioness", 1250), ("Zebra", 1900), ("Giraffe", 2550)),
    (("Parrot", 750), ("Leopard", 1550), ("Baboon", 2350)),
    (("Hippo", 650), ("Crocodile", 1350), ("Flamingo", 2050), ("Turtle", 2650)),
    (("Rhino", 700), ("Eagle", 1450), ("Antelope", 2300)),
    (("Elephant", 750), ("Gazelle", 1550), ("Wildebeest", 2350)),
)

LEVEL_TRAPS = (
    (900, 1600, 2250),
    (500, 1150, 1950),
    (450, 1000, 1700, 2350),
    (450, 1100, 1850),
    (500, 1150, 1950, 2600),
)

LEVEL_BONUSES = (
    (("star", 450, 110), ("star", 900, 130), ("heart", 1600, 130), ("star", 2250, 120)),
    (("star", 500, 130), ("heart", 1150, 130), ("star", 1950, 120)),
    (("star", 450, 130), ("star", 1000, 120), ("heart", 1700, 130), ("star", 2350, 120)),
    (("star", 450, 130), ("heart", 1100, 130), ("star", 1850, 120)),
    (("star", 500, 130), ("heart", 1150, 130), ("star", 1950, 120), ("heart", 2600, 130)),
)

BUTTON_WIDTH = 310
BUTTON_HEIGHT = 56

button_x = (WIDTH - BUTTON_WIDTH) // 2
start_y = HEIGHT // 2 - 125

btn_play = pygame.Rect(button_x, start_y, BUTTON_WIDTH, BUTTON_HEIGHT)
btn_rules = pygame.Rect(button_x, start_y + 70, BUTTON_WIDTH, BUTTON_HEIGHT)
btn_explanation = pygame.Rect(button_x, start_y + 140, BUTTON_WIDTH, BUTTON_HEIGHT)
btn_settings = pygame.Rect(button_x, start_y + 210, BUTTON_WIDTH, BUTTON_HEIGHT)
btn_quit = pygame.Rect(button_x, start_y + 280, BUTTON_WIDTH, BUTTON_HEIGHT)

btn_sound = pygame.Rect(WIDTH // 2 - 205, HEIGHT - 68, 190, 44)
btn_notifications = pygame.Rect(WIDTH // 2 + 15, HEIGHT - 68, 240, 44)

btn_back = pygame.Rect(WIDTH // 2 - 130, HEIGHT - 100, 260, 52)

btn_pause = pygame.Rect(WIDTH - 220, 15, 200, 45)
btn_resume = pygame.Rect(WIDTH // 2 - 140, 330, 280, 55)
btn_menu = pygame.Rect(WIDTH // 2 - 140, 405, 280, 55)
btn_next = pygame.Rect(WIDTH // 2 - 140, 350, 280, 55)
btn_restart = pygame.Rect(WIDTH // 2 - 140, 355, 280, 55)
btn_game_menu = pygame.Rect(WIDTH // 2 - 140, 430, 280, 55)

button_scales = {}


def draw_button(text, rect, mouse_pos, color=SAVANNA_GREEN):
    btn_id = (rect.x, rect.y, rect.width, rect.height)
    hover = rect.collidepoint(mouse_pos)

    target_scale = 1.07 if hover else 1.0
    current_scale = button_scales.get(btn_id, 1.0)
    current_scale += (target_scale - current_scale) * 0.18
    button_scales[btn_id] = current_scale

    scaled_w = int(rect.width * current_scale)
    scaled_h = int(rect.height * current_scale)

    anim_rect = pygame.Rect(0, 0, scaled_w, scaled_h)
    anim_rect.center = rect.center

    shadow_rect = anim_rect.move(0, 6)
    pygame.draw.rect(
        screen, (22, 14, 8), shadow_rect, border_radius=16
    )

    base_rect = anim_rect.move(0, 3)
    darker_color = tuple(max(0, c - 45) for c in color)

    pygame.draw.rect(
        screen, darker_color, base_rect, border_radius=15
    )

    boost = 22 if hover else 0
    main_color = tuple(min(255, c + boost) for c in color)

    pygame.draw.rect(
        screen, main_color, anim_rect, border_radius=15
    )

    highlight_rect = pygame.Rect(
        anim_rect.x + 6,
        anim_rect.y + 3,
        anim_rect.width - 12,
        anim_rect.height // 3
    )

    highlight_surf = pygame.Surface(
        (highlight_rect.width, highlight_rect.height),
        pygame.SRCALPHA
    )

    pygame.draw.rect(
        highlight_surf,
        (255, 245, 210, 32),
        highlight_surf.get_rect(),
        border_radius=10
    )

    screen.blit(highlight_surf, highlight_rect.topleft)

    border_col = GOLD_BRIGHT if hover else GOLD_BORDER

    pygame.draw.rect(
        screen, DARK_WOOD, anim_rect, 2, border_radius=15
    )

    inner_border = anim_rect.inflate(-4, -4)

    pygame.draw.rect(
        screen, border_col, inner_border, 2, border_radius=13
    )

    text_shadow = font_btn.render(text, True, (28, 18, 10))
    label = font_btn.render(text, True, (255, 248, 230))

    screen.blit(
        text_shadow,
        text_shadow.get_rect(
            center=(anim_rect.centerx, anim_rect.centery + 2)
        )
    )

    screen.blit(
        label,
        label.get_rect(center=anim_rect.center)
    )


def draw_high_score_badge():
    title_lbl = font_small.render("ЛУЧШИЙ РЕКОРД", True, GOLD_BORDER)
    score_lbl = font_btn.render(str(high_score), True, WHITE)

    badge_w = max(210, title_lbl.get_width() + 65)
    badge_h = 64

    badge_rect = pygame.Rect(
        WIDTH - badge_w - 22, 18, badge_w, badge_h
    )

    pygame.draw.rect(
        screen, (20, 12, 6), badge_rect.move(0, 5),
        border_radius=16
    )

    badge_surf = pygame.Surface(
        (badge_w, badge_h), pygame.SRCALPHA
    )

    pygame.draw.rect(
        badge_surf,
        (44, 29, 17, 225),
        badge_surf.get_rect(),
        border_radius=16
    )

    screen.blit(badge_surf, badge_rect.topleft)

    pygame.draw.rect(
        screen, DARK_WOOD, badge_rect, 2, border_radius=16
    )

    pygame.draw.rect(
        screen, GOLD_BORDER,
        badge_rect.inflate(-4, -4), 2, border_radius=14
    )

    cx, cy = badge_rect.x + 30, badge_rect.centery

    star_points = [
        (cx, cy - 13), (cx + 4, cy - 4), (cx + 13, cy - 3),
        (cx + 6, cy + 3), (cx + 8, cy + 12), (cx, cy + 7),
        (cx - 8, cy + 12), (cx - 6, cy + 3), (cx - 13, cy - 3),
        (cx - 4, cy - 4)
    ]

    pygame.draw.polygon(screen, (255, 200, 65), star_points)
    pygame.draw.polygon(screen, (140, 85, 15), star_points, 1)

    text_center_x = badge_rect.x + 52 + (badge_w - 58) // 2

    screen.blit(
        title_lbl,
        title_lbl.get_rect(
            center=(text_center_x, badge_rect.y + 20)
        )
    )

    screen.blit(
        score_lbl,
        score_lbl.get_rect(
            center=(text_center_x, badge_rect.y + 44)
        )
    )


def draw_dark_background():
    screen.blit(menu_background, (0, 0))

    shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    shade.fill((15, 20, 10, 85))
    screen.blit(shade, (0, 0))


def draw_main_menu(mouse_pos):
    draw_dark_background()
    draw_high_score_badge()

    title_shadow = font_title.render(
        "WILD WORLD", True, (25, 15, 5)
    )

    title = font_title.render(
        "WILD WORLD", True, YELLOW
    )

    sub_shadow = font_subtitle.render(
        "SAFARI RESCUE", True, (25, 15, 5)
    )

    subtitle = font_subtitle.render(
        "SAFARI RESCUE", True, (255, 245, 220)
    )

    screen.blit(
        title_shadow,
        title_shadow.get_rect(
            center=(WIDTH // 2 + 3, 78)
        )
    )

    screen.blit(
        title,
        title.get_rect(center=(WIDTH // 2, 75))
    )

    screen.blit(
        sub_shadow,
        sub_shadow.get_rect(
            center=(WIDTH // 2 + 2, 117)
        )
    )

    screen.blit(
        subtitle,
        subtitle.get_rect(center=(WIDTH // 2, 115))
    )

    draw_button("ИГРАТЬ", btn_play, mouse_pos, SAVANNA_GREEN)
    draw_button("ПРАВИЛА", btn_rules, mouse_pos, SAVANNA_OCHRE)
    draw_button("ПОЯСНЕНИЕ", btn_explanation, mouse_pos, SAVANNA_AMBER)
    draw_button("НАСТРОЙКИ", btn_settings, mouse_pos, SAVANNA_WOOD)
    draw_button("ВЫХОД", btn_quit, mouse_pos, SAVANNA_TERRA)

    sound_text = "ЗВУК: ВКЛ" if (sounds.enabled and not sounds.muted) else "ЗВУК: ВЫКЛ"

    notify_text = (
        "УВЕДОМЛЕНИЯ: ВКЛ"
        if notifications_enabled
        else "УВЕДОМЛЕНИЯ: ВЫКЛ"
    )

    draw_button(sound_text, btn_sound, mouse_pos, SAVANNA_GREEN)
    draw_button(notify_text, btn_notifications, mouse_pos, SAVANNA_SLATE)


def draw_information(title_text, lines, mouse_pos):
    draw_dark_background()

    title = font_title.render(title_text, True, YELLOW)

    screen.blit(
        title,
        title.get_rect(center=(WIDTH // 2, 145))
    )

    for index, line in enumerate(lines):
        text = font_rules.render(line, True, WHITE)

        screen.blit(
            text,
            text.get_rect(
                center=(WIDTH // 2, 245 + index * 48)
            )
        )

    draw_button("НАЗАД В МЕНЮ", btn_back, mouse_pos, SAVANNA_OCHRE)


def draw_settings(mouse_pos):
    draw_dark_background()

    title = font_title.render("НАСТРОЙКИ", True, YELLOW)

    screen.blit(
        title,
        title.get_rect(center=(WIDTH // 2, 180))
    )

    sound_text = "ЗВУК: ВКЛ" if sounds.enabled else "ЗВУК: ВЫКЛ"
    
    notify_text = (
        "УВЕДОМЛЕНИЯ: ВКЛ"
        if notifications_enabled
        else "УВЕДОМЛЕНИЯ: ВЫКЛ"
    )

    draw_button(sound_text, btn_sound, mouse_pos, SAVANNA_GREEN)
    draw_button(notify_text, btn_notifications, mouse_pos, SAVANNA_SLATE)
    draw_button("НАЗАД", btn_back, mouse_pos, SAVANNA_OCHRE)


all_animals = load_all_animals()


def start_level(level_idx, score=0, hp=3):
    world = World(level_idx)
    player = Player(world.ground_y)
    camera = Camera()
    missions = Missions()

    missions.score = score
    missions.total = len(LEVEL_ANIMALS[level_idx])

    ui = UI()

    animals = [
        Animal(name, all_animals[name], x, world.ground_y)
        for name, x in LEVEL_ANIMALS[level_idx]
    ]

    traps = [
        pygame.Rect(tx + 10, world.ground_y - 14, 16, 14)
        for tx in LEVEL_TRAPS[level_idx]
    ]

    bonuses = [
        Bonus(kind, bx, world.ground_y - offset_y)
        for kind, bx, offset_y in LEVEL_BONUSES[level_idx]
    ]

    return (
        world, player, camera, missions,
        ui, animals, traps, bonuses, hp
    )


current_level = 0

world, player, camera, missions, ui, animals, traps, bonuses, hp = start_level(0)

hurt_cooldown = 0
step_timer = 0

state = "MENU"
running = True


while running:
    dt = clock.tick(FPS)
    mouse_pos = pygame.mouse.get_pos()

    # =========================
    # ОБРАБОТКА СОБЫТИЙ
    # =========================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
            continue

        # Энциклопедия
        if state == "ENCYCLOPEDIA":

            encyclopedia.click_buttons(event)
            encyclopedia.handle_event(event)

            if not encyclopedia.active:
                state = "PLAYING"

            continue

        # Клавиатура
        if event.type == pygame.KEYDOWN:

            # Открытие энциклопедии
            if event.key == pygame.K_i and state == "PLAYING":
                encyclopedia.open()
                state = "ENCYCLOPEDIA"
                continue

            if event.key == pygame.K_ESCAPE:

                if state == "PLAYING":
                    state = "PAUSED"

                elif state == "PAUSED":
                    state = "PLAYING"

                elif state in ("RULES", "EXPLANATION", "SETTINGS"):
                    state = "MENU"

            if event.key == pygame.K_SPACE and state == "PLAYING":
                if player.on_ground:
                    play_sound("jump")

            if event.key == pygame.K_e and state == "PLAYING":

                for animal in animals:

                    if animal.can_discover(player):

                        missions.discover(animal)

                        # Добавление животного в энциклопедию
                        encyclopedia.discover(animal.name)

                        play_sound("discover")
                        notify("Животное изучено!")

                        if missions.score > high_score:
                            high_score = missions.score
                            save_high_score(high_score)

                        if missions.completed:
                            play_sound("win")

                            state = (
                                "NEXT_LEVEL"
                                if current_level + 1 < len(LEVELS)
                                else "VICTORY"
                            )

                            break

        # Мышь
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            if state in ("MENU", "SETTINGS") and btn_sound.collidepoint(event.pos):
                sound_enabled = sounds.toggle()
                continue

            if state == "MENU":

                if btn_play.collidepoint(event.pos):
                    current_level = 0

                    world, player, camera, missions, ui, animals, traps, bonuses, hp = start_level(
                        0, 0, 3
                    )

                    hurt_cooldown = 0
                    step_timer = 0
                    state = "PLAYING"

                elif btn_rules.collidepoint(event.pos):
                    state = "RULES"

                elif btn_explanation.collidepoint(event.pos):
                    state = "EXPLANATION"

                elif btn_settings.collidepoint(event.pos):
                    state = "SETTINGS"

                elif btn_notifications.collidepoint(event.pos):
                    notifications_enabled = not notifications_enabled

                elif btn_quit.collidepoint(event.pos):
                    running = False

            elif state == "SETTINGS":

                if btn_notifications.collidepoint(event.pos):
                    notifications_enabled = not notifications_enabled

                elif btn_back.collidepoint(event.pos):
                    state = "MENU"

            elif state in ("RULES", "EXPLANATION"):

                if btn_back.collidepoint(event.pos):
                    state = "MENU"

            elif state == "PLAYING":

                if btn_pause.collidepoint(event.pos):
                    state = "PAUSED"

            elif state == "PAUSED":

                if btn_resume.collidepoint(event.pos):
                    state = "PLAYING"

                elif btn_menu.collidepoint(event.pos):
                    state = "MENU"

            elif state == "NEXT_LEVEL":

                if btn_next.collidepoint(event.pos):
                    current_level += 1

                    world, player, camera, missions, ui, animals, traps, bonuses, hp = start_level(
                        current_level,
                        missions.score,
                        hp
                    )

                    state = "PLAYING"

            elif state in ("VICTORY", "GAME_OVER"):

                if btn_restart.collidepoint(event.pos):
                    current_level = 0

                    world, player, camera, missions, ui, animals, traps, bonuses, hp = start_level(
                        0, 0, 3
                    )

                    state = "PLAYING"

                elif btn_game_menu.collidepoint(event.pos):
                    state = "MENU"

    # =========================
    # ОБНОВЛЕНИЕ ИГРЫ
    # =========================

    if state == "PLAYING":

        player.update(pygame.key.get_pressed(), dt)

        if player.on_ground and abs(player.velocity_x) > 0.5:
            step_timer += dt
            step_delay = 220 if player.state == "run" else 360

            if step_timer >= step_delay:
                play_sound("step")
                step_timer = 0
        else:
            step_timer = 200

        for animal in animals:
            animal.update()

        camera.update(player)

        for bonus in bonuses:

            if not bonus.collected:
                bonus.update()

                if player.rect.colliderect(bonus.rect):
                    bonus.collected = True
                    play_sound("bonus")

                    if bonus.kind == "star":
                        missions.score += 50
                        notify("+50 ОЧКОВ!")

                        if missions.score > high_score:
                            high_score = missions.score
                            save_high_score(high_score)

                    elif bonus.kind == "heart":
                        hp = min(3, hp + 1)
                        notify("ЗДОРОВЬЕ ВОССТАНОВЛЕНО!")

        if hurt_cooldown > 0:
            hurt_cooldown -= 1

        for trap in traps:

            if player.rect.colliderect(trap) and hurt_cooldown == 0:
                hp -= 1
                hurt_cooldown = 60

                play_sound("hurt")
                notify("ОСТОРОЖНО! ПОТЕРЯНО 1 HP!")

                if hp <= 0:
                    state = "GAME_OVER"
                    break

    if notification_timer > 0:
        notification_timer -= dt

    # =========================
    # ОТРИСОВКА ЭКРАНОВ
    # =========================

    if state == "MENU":
        draw_main_menu(mouse_pos)

    elif state == "RULES":
        draw_information(
            "ПРАВИЛА ИГРЫ",
            [
                "Исследуй пять локаций африканской саванны.",
                "Находи и изучай всех животных.",
                "Избегай опасных препятствий.",
                "Собирай звёзды и аптечки.",
                "Выполни все задания, чтобы победить!"
            ],
            mouse_pos
        )

    elif state == "EXPLANATION":
        draw_information(
            "УПРАВЛЕНИЕ",
            [
                "A / D или стрелки — движение.",
                "SHIFT — бег.",
                "SPACE — прыжок.",
                "S — присесть.",
                "E — изучить животное рядом.",
                "I — открыть энциклопедию животных.",
                "ESC — пауза."
            ],
            mouse_pos
        )

    elif state == "SETTINGS":
        draw_settings(mouse_pos)

    elif state == "ENCYCLOPEDIA":
        encyclopedia.draw()

    elif state in (
        "PLAYING", "PAUSED",
        "NEXT_LEVEL", "VICTORY", "GAME_OVER"
    ):

        screen.fill(BLACK)
        world.draw(screen, camera.x)

        for trap in traps:
            tx = trap.x - 10 - int(camera.x)
            ty = trap.y - 8

            pygame.draw.ellipse(
                screen, (255, 240, 200),
                (tx - 2, ty + 2, 40, 22)
            )

            pygame.draw.ellipse(
                screen, (35, 110, 45),
                (tx, ty + 4, 36, 18)
            )

            pygame.draw.circle(
                screen, (45, 135, 55),
                (tx + 10, ty + 8), 8
            )

            pygame.draw.circle(
                screen, (45, 135, 55),
                (tx + 18, ty + 6), 9
            )

            pygame.draw.circle(
                screen, (45, 135, 55),
                (tx + 26, ty + 8), 8
            )

            for sx in (tx + 9, tx + 18, tx + 27):
                pygame.draw.polygon(
                    screen,
                    (240, 60, 60),
                    [
                        (sx - 3, ty + 4),
                        (sx, ty - 4),
                        (sx + 3, ty + 4)
                    ]
                )

        for bonus in bonuses:
            bonus.draw(screen, camera.x)

        for animal in animals:
            animal.draw(screen, camera.x, player)

        player.draw(screen, camera.x)

        if state == "PLAYING":
            ui.draw(screen, missions, hp, high_score)

            lvl_txt = font_small.render(
                world.level_name, True, YELLOW
            )

            lvl_bg = pygame.Surface(
                (lvl_txt.get_width() + 24, 36),
                pygame.SRCALPHA
            )

            lvl_bg.fill((0, 0, 0, 150))

            screen.blit(
                lvl_bg,
                (WIDTH // 2 - lvl_bg.get_width() // 2, 12)
            )

            screen.blit(
                lvl_txt,
                lvl_txt.get_rect(center=(WIDTH // 2, 30))
            )

            draw_button(
                "ПАУЗА (ESC)",
                btn_pause,
                mouse_pos,
                SAVANNA_WOOD
            )

        if notification_timer > 0 and notifications_enabled:
            message = font_btn.render(
                notification_text, True, YELLOW
            )

            message_bg = pygame.Surface(
                (message.get_width() + 35, 48),
                pygame.SRCALPHA
            )

            message_bg.fill((0, 0, 0, 180))

            screen.blit(
                message_bg,
                (
                    WIDTH // 2 - message_bg.get_width() // 2,
                    HEIGHT - 90
                )
            )

            screen.blit(
                message,
                message.get_rect(
                    center=(WIDTH // 2, HEIGHT - 66)
                )
            )

        if state == "PAUSED":
            shade = pygame.Surface(
                (WIDTH, HEIGHT), pygame.SRCALPHA
            )

            shade.fill((0, 0, 0, 180))
            screen.blit(shade, (0, 0))

            title = font_title.render("ПАУЗА", True, WHITE)

            screen.blit(
                title,
                title.get_rect(center=(WIDTH // 2, 230))
            )

            draw_button(
                "ПРОДОЛЖИТЬ",
                btn_resume,
                mouse_pos,
                SAVANNA_GREEN
            )

            draw_button(
                "ГЛАВНОЕ МЕНЮ",
                btn_menu,
                mouse_pos,
                SAVANNA_TERRA
            )

        elif state == "NEXT_LEVEL":
            shade = pygame.Surface(
                (WIDTH, HEIGHT), pygame.SRCALPHA
            )

            shade.fill((0, 0, 0, 180))
            screen.blit(shade, (0, 0))

            title = font_title.render(
                "УРОВЕНЬ ПРОЙДЕН!", True, YELLOW
            )

            screen.blit(
                title,
                title.get_rect(center=(WIDTH // 2, 250))
            )

            draw_button(
                "СЛЕДУЮЩИЙ УРОВЕНЬ",
                btn_next,
                mouse_pos,
                SAVANNA_GREEN
            )

        elif state in ("VICTORY", "GAME_OVER"):
            shade = pygame.Surface(
                (WIDTH, HEIGHT), pygame.SRCALPHA
            )

            shade.fill((0, 0, 0, 190))
            screen.blit(shade, (0, 0))

            header = (
                "ПОБЕДА! ВСЕ УРОВНИ ПРОЙДЕНЫ"
                if state == "VICTORY"
                else "ИГРА ОКОНЧЕНА"
            )

            title = font_title.render(
                header,
                True,
                YELLOW if state == "VICTORY" else SAVANNA_TERRA
            )

            score_info = font_btn.render(
                f"Счёт: {missions.score} | Рекорд: {high_score}",
                True,
                WHITE
            )

            screen.blit(
                title,
                title.get_rect(center=(WIDTH // 2, 210))
            )

            screen.blit(
                score_info,
                score_info.get_rect(center=(WIDTH // 2, 280))
            )

            draw_button(
                "ИГРАТЬ СНОВА",
                btn_restart,
                mouse_pos,
                SAVANNA_GREEN
            )

            draw_button(
                "ГЛАВНОЕ МЕНЮ",
                btn_game_menu,
                mouse_pos,
                SAVANNA_TERRA
            )

    pygame.display.flip()


pygame.quit()
sys.exit()
